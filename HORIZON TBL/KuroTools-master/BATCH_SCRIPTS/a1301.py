from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "a1301",
	varin= [['lastChr', UNDEF(0x1)],['lastMenuSel', UNDEF(0x0)]],
	varout= [],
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
	name= "EndingCut1",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut10",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut11",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut12",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut13",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut14",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut15",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut16",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut20",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut3",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut4",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut5",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut6",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut7",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut8",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EndingCut9",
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
	name= "MayaEvent00_00_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MomaltSetting",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OfficeSettingEvening",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OfficeSettingMorning",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OfficeSettingNight",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OfficeSettingNightLightOff",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "OfficeSettingNoon",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PlayFrame",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1)],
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
	name= "ReleaseEffect",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "RoofTopSetting",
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
	name= "chr_attach_set_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_create_joint_controller",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_face",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_load_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x2), UNDEF(0xa), UNDEF(0xa)],
	output_args = ['', ''],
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
	name= "chr_look_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0), INT(0)],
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
	name= "chr_set_joint_scl",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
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
	name= "effect_attach_maya_scene_node",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)],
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
	name= "effect_set_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "event_get_mode",
	input_args  = [],
	output_args = [],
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
	name= "fade_in",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), FLOAT(0.0), INT(0)],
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
	name= "map_change_env",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_play_animeclip",
	input_args  = [UNDEF(0x2), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_animeclip_speed",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_set_pos",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_obj_wait_animeclip_frame",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_atomosphere_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_fog_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "map_set_shadow_color",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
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
	name= "officeCamera",
	input_args  = [],
	output_args = [],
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
	name= "screen_dof_set_blur_level",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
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
	name= "screen_dof_set_focus_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "set_global_work",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_cinema_frame",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x1a500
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
#original file addr: 0x1a52a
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
#original file addr: 0x1a545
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
#original file addr: 0x1a56a
    set_current_function("chr_look_chr")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_chr

    Command("Cmd_characters_05", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a58a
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
#original file addr: 0x1a5be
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
#original file addr: 0x1a5e8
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
#original file addr: 0x1a608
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
#original file addr: 0x1a637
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
#original file addr: 0x1a666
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
#original file addr: 0x1a68b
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
#original file addr: 0x1a6b0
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
#original file addr: 0x1a6d0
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
#original file addr: 0x1a6e6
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
#original file addr: 0x1a701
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
#original file addr: 0x1a730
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
#original file addr: 0x1a755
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
#original file addr: 0x1a767
    set_current_function("set_global_work")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions set_global_work

    Command("Cmd_system_0D", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a782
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
#original file addr: 0x1a78f
    set_current_function("map_change_env")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_change_env

    Command("Cmd_map_0A", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a7a5
    set_current_function("map_obj_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_play_animeclip

    Command("Cmd_map_15", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a7cf
    set_current_function("map_obj_wait_animeclip_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_wait_animeclip_frame

    Command("Cmd_map_17", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a7ef
    set_current_function("map_obj_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(37), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_pos

    Command("Cmd_map_25", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a814
    set_current_function("map_set_shadow_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(57), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_shadow_color

    Command("Cmd_map_39", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a83e
    set_current_function("map_set_fog_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(59), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_fog_param

    Command("Cmd_map_3B", [LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_10", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a881
    set_current_function("map_set_atomosphere_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(61), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_set_atomosphere_param

    Command("Cmd_map_3D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a8b0
    set_current_function("map_obj_set_animeclip_speed")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(93), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_obj_set_animeclip_speed

    Command("Cmd_Auto_Fix_11_93", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a8d0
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
#original file addr: 0x1a8f5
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
#original file addr: 0x1a90b
    set_current_function("chr_load_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_load_animeclip

    Command("Cmd_characters_21", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a935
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
#original file addr: 0x1a956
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
#original file addr: 0x1a976
    set_current_function("chr_attach_set_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(93), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_set_offset

    Command("Cmd_characters_5D", [LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_11", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a9ba
    set_current_function("chr_face")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(94), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_face

    Command("Cmd_characters_5E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a9d5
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
#original file addr: 0x1a9ff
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
#original file addr: 0x1aa1f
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
#original file addr: 0x1aa3a
    set_current_function("chr_create_joint_controller")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(129), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_create_joint_controller

    Command("Cmd_characters_81", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1aa55
    set_current_function("chr_set_joint_scl")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(133), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_scl

    Command("Cmd_characters_85", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1aa8e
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
#original file addr: 0x1aaa4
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
#original file addr: 0x1aac4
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
#original file addr: 0x1aafd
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
#original file addr: 0x1ab36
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
#original file addr: 0x1ab6a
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
#original file addr: 0x1ab94
    set_current_function("TALK_END")
    add_struct(
	id = 68,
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
#original file addr: 0x1abdd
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
#original file addr: 0x1abfc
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
#original file addr: 0x1ac23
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
#original file addr: 0x1ac2c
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
#original file addr: 0x1ac51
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
#original file addr: 0x1ac71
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
#original file addr: 0x1ac9b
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
#original file addr: 0x1acb1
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
#original file addr: 0x1acc3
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
#original file addr: 0x1acd5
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
#original file addr: 0x1acf0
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
#original file addr: 0x1ad02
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
#original file addr: 0x1ad27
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
#original file addr: 0x1ad47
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
#original file addr: 0x1ad76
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
#original file addr: 0x1adbe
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
#original file addr: 0x1ae15
    set_current_function("effect_set_color")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(14), UNDEF(0x0), INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions effect_set_color

    Command("Cmd_unknown_5_13", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ae49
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
#original file addr: 0x1ae73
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
#original file addr: 0x1ae89
    set_current_function("screen_dof_set_blur_level")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_blur_level

    Command("Cmd_unknown_8_06", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1aea9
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
#original file addr: 0x1aec4
    set_current_function("screen_dof_set_focus_range")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions screen_dof_set_focus_range

    Command("Cmd_unknown_8_0A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1aee9
    set_current_function("ui_close_cinema_frame")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

#Instructions ui_close_cinema_frame

    Command("Cmd_ui_08", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1aef6
    set_current_function("Init")
    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("party_clear", [INT(-1)])
    CallFunction("party_join", [INT(63), INT(-1), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1af35
    set_current_function("Reinit")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), FLOAT(-0.29399991035461426), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(9.641998291015625), UNDEF(0x0), FLOAT(148.7139892578125), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'chr9990', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), FLOAT(-0.20299994945526123), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(8.635997772216797), UNDEF(0x0), FLOAT(353.989013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(40000), UNDEF(0x0), 'a1301.TK_Front', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    AssignVar("VAR_0", 'エンディング撮影部屋2です')
    POP2(1)
    CallFunction("chr_set_pos", [INT(65533), FLOAT(-0.29399991035461426), FLOAT(0.0), FLOAT(9.641998291015625), FLOAT(148.7139892578125)])
    CallFunction("chr_create", [INT(40000), 'chr9990', '', INT(0)])
    CallFunction("chr_set_pos", [INT(40000), FLOAT(-0.20299994945526123), FLOAT(0.0), FLOAT(8.635997772216797), FLOAT(353.989013671875)])
    CallFunction("chr_set_talk_event", [INT(40000), 'a1301.TK_Front'])
    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1aff1
    set_current_function("TK_Front")
    add_struct(
	id = 31,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Jump to Fixed Point Camera Room 1', UNDEF(0x0), INT(25), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 1: Van is sleeping on the couch.', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 2: Agnès with Yumé has just arrived for a part-time job.', UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 3: Van yawning sleepily', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 4: Agnès with some sweets that look expensive.', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 5: Respond to request from Marielle + Towa.', UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Cut 6: I'm going out to solve the request.", UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 7: Risette cleans the office. Quatre enters the room.', UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 8: Paulette called me to Montmart.', UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 9: Shizuna appears from the ceiling', UNDEF(0x0), INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 10: Lunch at Montmartre', UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Cut 11: Judith comes in, smiles, and lets us know what's going on.", UNDEF(0x0), INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 12: Bergard arrives with Celis and Rion', UNDEF(0x0), INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 13: Bergard and Van reunite.', UNDEF(0x0), INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 14: Tea party at the office in the evening', UNDEF(0x0), INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), "Cut 15: Van is shocked to find that Agnès' sweets have disappeared.", UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 16: Van popping out.', UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'Cut 20: Return to the office and disperse respectively', UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [INT(204), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 20,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.29399991035461426), UNDEF(0x0), FLOAT(1.5999999046325684), UNDEF(0x0), FLOAT(9.641998291015625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.0), UNDEF(0x0), FLOAT(148.7139892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 32,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions TK_Front

    CallFunction("TALK_BEGIN", [INT(0), FLOAT(4.0)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", INT(0))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")

    Label("Loc_5")

    JumpWhenFalse("Loc_2", INT(1))
    CallFunction("menu_create", [INT(0), INT(0), INT(22), INT(32)])
    CallFunction("menu_additem", [INT(0), 'Pular para Câmera de Ponto Fixo Sala 1', INT(25)])
    CallFunction("menu_additem", [INT(0), 'Cut 1: Van está dormindo no sofá.', INT(1)])
    CallFunction("menu_additem", [INT(0), 'Cut 2: Agnès com Yumé acabou de chegar pro trabalho de meio período.', INT(2)])
    CallFunction("menu_additem", [INT(0), 'Cut 3: Van bocejando de sono', INT(3)])
    CallFunction("menu_additem", [INT(0), 'Cut 4: Agnès com uns doces que parecem caros.', INT(4)])
    CallFunction("menu_additem", [INT(0), 'Cut 5: Responder ao pedido de Marielle + Towa.', INT(5)])
    CallFunction("menu_additem", [INT(0), 'Cut 6: Saindo pra resolver o pedido.', INT(6)])
    CallFunction("menu_additem", [INT(0), 'Cut 7: Risette limpa o escritório. Quatre entra na sala.', INT(7)])
    CallFunction("menu_additem", [INT(0), 'Cut 8: Paulette me chamou pro Montmart.', INT(8)])
    CallFunction("menu_additem", [INT(0), 'Cut 9: Shizuna aparece do teto', INT(9)])
    CallFunction("menu_additem", [INT(0), 'Cut 10: Almoço no Montmartre', INT(10)])
    CallFunction("menu_additem", [INT(0), 'Cut 11: Judith entra, sorri e conta o que tá rolando.', INT(11)])
    CallFunction("menu_additem", [INT(0), 'Cut 12: Bergard chega com Celis e Rion', INT(12)])
    CallFunction("menu_additem", [INT(0), 'Cut 13: Reencontro de Bergard e Van.', INT(13)])
    CallFunction("menu_additem", [INT(0), 'Cut 14: Chá no escritório à tarde', INT(14)])
    CallFunction("menu_additem", [INT(0), 'Cut 15: Van fica chocado ao ver que os doces da Agnès sumiram.', INT(15)])
    CallFunction("menu_additem", [INT(0), 'Cut 16: Van aparecendo de repente.', INT(16)])
    CallFunction("menu_additem", [INT(0), 'Cut 20: Volta pro escritório e cada um pro seu canto', INT(20)])
    CallFunction("menu_set_cursor_pos", [INT(0), Load32(1)])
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
    STORE32(1)
    CallFunction("set_global_work", [INT(204), LoadVar("VAR_0")])
    CallFunction("MayaEvent00_00_01", [])
    JumpWhenFalse("Loc_4", equal(LoadVar("VAR_2"), INT(0)))
    POP(4)
    JUMP('Loc_2')

    Label("Loc_4")

    POP(4)
    JUMP('Loc_5')

    Label("Loc_2")

    CallFunction("camera_lookat", [FLOAT(-0.29399991035461426), FLOAT(1.5999999046325684), FLOAT(9.641998291015625), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.0), FLOAT(148.7139892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("TALK_END", [])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    POP(8)
    Return()
#-------------------------
#original file addr: 0x1b498
    set_current_function("MayaEvent00_00_01")
    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(204), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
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
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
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
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'a1300', UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [INT(204), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 10,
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
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 16,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 17,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 18,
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
	id = 11,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), 'a1300', UNDEF(0x0)],
    )

#Instructions MayaEvent00_00_01

    AssignVar("VAR_0", UNDEF(0x0))
    CallFunction("global_work", [INT(204)])
    AssignVar("VAR_1", LoadResult(0))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    JumpWhenFalse("Loc_6", loweroreq(LoadVar("VAR_0"), INT(1)))
    CallFunction("EndingCut1", [])

    Label("Loc_6")

    JumpWhenFalse("Loc_7", equal(LoadVar("VAR_0"), INT(2)))
    CallFunction("EndingCut2", [])

    Label("Loc_7")

    JumpWhenFalse("Loc_8", equal(LoadVar("VAR_0"), INT(3)))
    CallFunction("EndingCut3", [])

    Label("Loc_8")

    JumpWhenFalse("Loc_9", equal(LoadVar("VAR_0"), INT(4)))
    CallFunction("EndingCut4", [])

    Label("Loc_9")

    JumpWhenFalse("Loc_10", equal(LoadVar("VAR_0"), INT(5)))
    CallFunction("EndingCut5", [])

    Label("Loc_10")

    JumpWhenFalse("Loc_11", equal(LoadVar("VAR_0"), INT(6)))
    CallFunction("EndingCut6", [])

    Label("Loc_11")

    JumpWhenFalse("Loc_12", equal(LoadVar("VAR_0"), INT(7)))
    CallFunction("EndingCut7", [])

    Label("Loc_12")

    JumpWhenFalse("Loc_13", equal(LoadVar("VAR_0"), INT(8)))
    CallFunction("EndingCut8", [])

    Label("Loc_13")

    JumpWhenFalse("Loc_14", equal(LoadVar("VAR_0"), INT(9)))
    CallFunction("EndingCut9", [])

    Label("Loc_14")

    JumpWhenFalse("Loc_15", equal(LoadVar("VAR_0"), INT(10)))
    CallFunction("EndingCut10", [])

    Label("Loc_15")

    JumpWhenFalse("Loc_16", equal(LoadVar("VAR_0"), INT(11)))
    CallFunction("EndingCut11", [])

    Label("Loc_16")

    JumpWhenFalse("Loc_17", equal(LoadVar("VAR_0"), INT(12)))
    CallFunction("EndingCut12", [])

    Label("Loc_17")

    JumpWhenFalse("Loc_18", equal(LoadVar("VAR_0"), INT(13)))
    CallFunction("EndingCut13", [])

    Label("Loc_18")

    JumpWhenFalse("Loc_19", equal(LoadVar("VAR_0"), INT(14)))
    CallFunction("EndingCut14", [])

    Label("Loc_19")

    JumpWhenFalse("Loc_20", equal(LoadVar("VAR_0"), INT(15)))
    CallFunction("EndingCut15", [])

    Label("Loc_20")

    JumpWhenFalse("Loc_21", equal(LoadVar("VAR_0"), INT(16)))
    CallFunction("EndingCut16", [])

    Label("Loc_21")

    JumpWhenFalse("Loc_22", equal(LoadVar("VAR_0"), INT(20)))
    CallFunction("EndingCut20", [])

    Label("Loc_22")

    JumpWhenFalse("Loc_23", equal(LoadVar("VAR_0"), INT(25)))
    Command("Cmd_map_00", ['a1300'])

    Label("Loc_23")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x1b702
    set_current_function("officeCamera")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-21.725997924804688), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.018999993801116943), UNDEF(0x0), FLOAT(1.7739996910095215), UNDEF(0x0), FLOAT(0.804999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.018999993801116943), UNDEF(0x0), FLOAT(1.7739996910095215), UNDEF(0x0), FLOAT(0.804999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-6.993999481201172), UNDEF(0x0), FLOAT(171.052978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.116998672485352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-21.725997924804688), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.018999993801116943), UNDEF(0x0), FLOAT(1.7739996910095215), UNDEF(0x0), FLOAT(0.804999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.018999993801116943), UNDEF(0x0), FLOAT(1.7739996910095215), UNDEF(0x0), FLOAT(0.804999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-6.993999481201172), UNDEF(0x0), FLOAT(171.052978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.116998672485352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

#Instructions officeCamera

    CallFunction("chr_create", [INT(59900), 'chrx010', '', or1(or1(or1(INT(2), INT(8)), INT(16)), INT(4))])
    CallFunction("chr_set_pos", [INT(59900), FLOAT(-21.725997924804688), FLOAT(4.271999359130859), FLOAT(18.37999725341797), FLOAT(0.0)])
    CallFunction("camera_lookat_chr", [INT(59900), '', FLOAT(0.018999993801116943), FLOAT(1.7739996910095215), FLOAT(0.804999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr2", [INT(59900), '', FLOAT(0.018999993801116943), FLOAT(1.7739996910095215), FLOAT(0.804999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(59900), FLOAT(-6.993999481201172), FLOAT(171.052978515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.116998672485352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(42.0), INT(0), INT(3), INT(-1)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b879
    set_current_function("OfficeSettingMorning")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_99_01_00_01', UNDEF(0x0), 'ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(-5.560998916625977), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.362998962402344), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/edmy00_00_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/edmy00_00_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(-18.920997619628906), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(12.558998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = ['ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_99_01_00_01', UNDEF(0x0), 'ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(-5.560998916625977), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.362998962402344), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), 'event/edmy00_00_02', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/edmy00_00_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(-18.920997619628906), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(12.558998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = ['ev_99_01_00_01', UNDEF(0x0)],
    )

#Instructions OfficeSettingMorning

    CallFunction("officeCamera", [])
    CallFunction("map_change_env", [INT(4)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_99_01_00_01', 'ev_99_01_00_01', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(-5.560998916625977), FLOAT(0.25), FLOAT(21.362998962402344), FLOAT(90.0), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3041), 'event/evmy00_01_00_00', INT(1)])
    CallFunction("effect_load", [INT(65535), INT(3043), 'event/edmy00_00_02', INT(1)])
    CallFunction("map_set_atomosphere_param", [INT(5), FLOAT(10.0), FLOAT(0.3999999761581421), INT(1), INT(0), INT(3)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(540), 'Eff_Point1', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(541), 'Eff_Point2', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3042), 'event/edmy00_00_03', INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3042), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(541), FLOAT(-18.920997619628906), FLOAT(4.25), FLOAT(12.558998107910156), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(541), FLOAT(0.75), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_99_01_00_01', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bb9a
    set_current_function("OfficeSettingNoon")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_99_01_00_01', UNDEF(0x0), 'ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(-5.560998916625977), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.362998962402344), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/edmy00_00_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(-18.920997619628906), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(12.558998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = ['ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_99_01_00_01', UNDEF(0x0), 'ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(-5.560998916625977), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.362998962402344), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), 'event/edmy00_00_03', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(-18.920997619628906), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(12.558998107910156), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = ['ev_99_01_00_01', UNDEF(0x0)],
    )

#Instructions OfficeSettingNoon

    CallFunction("officeCamera", [])
    CallFunction("map_change_env", [INT(0)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_99_01_00_01', 'ev_99_01_00_01', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(-5.560998916625977), FLOAT(0.25), FLOAT(21.362998962402344), FLOAT(90.0), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3041), 'event/evmy00_01_00_00', INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(540), 'Eff_Point1', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(540), FLOAT(0.5), FLOAT(0.5999999046325684), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_color", [INT(65535), INT(541), FLOAT(0.5), FLOAT(0.5999999046325684), FLOAT(0.6999998092651367), FLOAT(0.0), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(541), 'Eff_Point2', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3042), 'event/edmy00_00_03', INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3042), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(541), FLOAT(-18.920997619628906), FLOAT(4.25), FLOAT(12.558998107910156), INT(0), INT(0), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_alpha", [INT(65535), INT(541), FLOAT(0.25), FLOAT(0.0), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_99_01_00_01', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bed3
    set_current_function("OfficeSettingEvening")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09000000357627869), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_99_01_00_01', UNDEF(0x0), 'ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(-5.560998916625977), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.362998962402344), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = ['ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(10.0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09000000357627869), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.009999997913837433), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = ['mayacam_m_ev_99_01_00_01', UNDEF(0x0), 'ev_99_01_00_01', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), FLOAT(-5.560998916625977), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.362998962402344), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(541), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = ['ev_99_01_00_01', UNDEF(0x0)],
    )

#Instructions OfficeSettingEvening

    CallFunction("officeCamera", [])
    CallFunction("map_change_env", [INT(0)])
    CallFunction("map_set_fog_param", [FLOAT(1.0), FLOAT(0.5), FLOAT(0.25), INT(5), INT(30), FLOAT(0.3999999761581421), INT(0), FLOAT(100.0), FLOAT(0.0), INT(3)])
    CallFunction("map_set_atomosphere_param", [INT(5), FLOAT(10.0), FLOAT(0.3999999761581421), INT(1), INT(0), INT(3)])
    CallFunction("map_set_shadow_color", [FLOAT(0.09000000357627869), FLOAT(0.019999995827674866), FLOAT(0.009999997913837433), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_range", [INT(0), INT(10), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_focus_camera_look", [FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("event_maya_scene_load_animeclip", ['mayacam_m_ev_99_01_00_01', 'ev_99_01_00_01', INT(0)])
    CallFunction("event_maya_scene_set_origin", [INT(65535), FLOAT(-5.560998916625977), FLOAT(0.25), FLOAT(21.362998962402344), FLOAT(90.0), INT(0)])
    CallFunction("effect_load", [INT(65535), INT(3041), 'event/evmy00_01_00_00', INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(540), 'Eff_Point1', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)])
    CallFunction("effect_set_color", [INT(65535), INT(540), INT(1), FLOAT(0.5999999046325684), FLOAT(0.3999999761581421), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(541), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_color", [INT(65535), INT(541), INT(1), FLOAT(0.5999999046325684), FLOAT(0.3999999761581421), FLOAT(0.0), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(541), 'Eff_Point2', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), FLOAT(1.0), FLOAT(1.0), INT(3), INT(0)])
    CallFunction("event_maya_scene_play_animeclip", ['ev_99_01_00_01', INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c257
    set_current_function("OfficeSettingNight")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions OfficeSettingNight

    CallFunction("officeCamera", [])
    CallFunction("map_change_env", [INT(3)])
    CallFunction("map_set_fog_param", [FLOAT(0.0), FLOAT(0.25), INT(1), INT(5), INT(30), FLOAT(0.19999998807907104), INT(0), FLOAT(100.0), FLOAT(0.0), INT(3)])
    CallFunction("map_set_atomosphere_param", [INT(5), FLOAT(30.0), FLOAT(0.0), INT(1), INT(0), INT(3)])
    CallFunction("map_set_shadow_color", [FLOAT(0.0299999937415123), FLOAT(0.07999998331069946), FLOAT(0.09999999403953552), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c365
    set_current_function("OfficeSettingNightLightOff")
    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.019999995827674866), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = ['c00lig05_vanOffice', UNDEF(0x0), INT(-19), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(20.29999542236328), UNDEF(0x0)],
    )

#Instructions OfficeSettingNightLightOff

    CallFunction("officeCamera", [])
    CallFunction("map_change_env", [INT(6)])
    CallFunction("map_set_fog_param", [FLOAT(0.0), FLOAT(0.019999995827674866), FLOAT(0.07999998331069946), INT(1), INT(10), FLOAT(0.7999999523162842), INT(0), FLOAT(100.0), FLOAT(0.0), INT(3)])
    CallFunction("map_set_atomosphere_param", [INT(5), FLOAT(30.0), FLOAT(0.0), INT(1), INT(0), INT(3)])
    CallFunction("map_set_shadow_color", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    CallFunction("map_obj_set_pos", ['c00lig05_vanOffice', INT(-19), INT(6), FLOAT(20.29999542236328)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c49a
    set_current_function("MomaltSetting")
    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-11.099998474121094), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.527999877929688), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-1.7199997901916504), UNDEF(0x0), FLOAT(2.255000114440918), UNDEF(0x0), FLOAT(1.4579997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-1.7199997901916504), UNDEF(0x0), FLOAT(2.255000114440918), UNDEF(0x0), FLOAT(1.4579997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-7.114999771118164), UNDEF(0x0), FLOAT(110.63897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.842998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(15.090999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(17.406997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(25.342994689941406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(27.38599395751953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'chr5400', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(4.757999420166016), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(18.25499725341797), UNDEF(0x0), FLOAT(210.39996337890625), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), 'chrx010', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-11.099998474121094), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.527999877929688), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 37,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-1.7199997901916504), UNDEF(0x0), FLOAT(2.255000114440918), UNDEF(0x0), FLOAT(1.4579997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-1.7199997901916504), UNDEF(0x0), FLOAT(2.255000114440918), UNDEF(0x0), FLOAT(1.4579997062683105), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [INT(59900), UNDEF(0x0), FLOAT(-7.114999771118164), UNDEF(0x0), FLOAT(110.63897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.842998504638672), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(39.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), 'event/evmy00_01_00_00', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(15.090999603271484), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(17.406997680664062), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(25.342994689941406), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0), INT(540), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), FLOAT(-5.597999572753906), UNDEF(0x0), FLOAT(1.691999912261963), UNDEF(0x0), FLOAT(27.38599395751953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(270), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(540), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'chr5400', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), FLOAT(4.757999420166016), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(18.25499725341797), UNDEF(0x0), FLOAT(210.39996337890625), UNDEF(0x0)],
    )

#Instructions MomaltSetting

    CallFunction("chr_create", [INT(59900), 'chrx010', '', or1(or1(or1(INT(2), INT(8)), INT(16)), INT(4))])
    CallFunction("chr_set_pos", [INT(59900), FLOAT(-11.099998474121094), FLOAT(0.25), FLOAT(21.527999877929688), INT(0)])
    CallFunction("camera_lookat_chr", [INT(59900), '', FLOAT(-1.7199997901916504), FLOAT(2.255000114440918), FLOAT(1.4579997062683105), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr2", [INT(59900), '', FLOAT(-1.7199997901916504), FLOAT(2.255000114440918), FLOAT(1.4579997062683105), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(59900), FLOAT(-7.114999771118164), FLOAT(110.63897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.842998504638672), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(39.0), INT(0), INT(3), INT(-1)])
    CallFunction("map_change_env", [INT(0)])
    CallFunction("map_set_fog_param", [FLOAT(1.0), INT(1), INT(1), INT(5), INT(30), FLOAT(0.19999998807907104), INT(0), FLOAT(100.0), FLOAT(0.0), INT(3)])
    CallFunction("map_set_atomosphere_param", [INT(5), FLOAT(30.0), FLOAT(0.2999999523162842), INT(1), INT(0), INT(3)])
    CallFunction("map_set_shadow_color", [FLOAT(0.07999998331069946), FLOAT(0.07999998331069946), FLOAT(0.09999999403953552), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", FLOAT(0.3999999761581421))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    AssignVar("VAR_1", UNDEF(0x0))
    AssignVar("VAR_2", FLOAT(0.5))
    SetVarToAnotherVarValue("VAR_1", input="VAR_2")
    AssignVar("VAR_2", UNDEF(0x0))
    AssignVar("VAR_3", FLOAT(0.7999999523162842))
    SetVarToAnotherVarValue("VAR_2", input="VAR_3")
    AssignVar("VAR_3", UNDEF(0x0))
    AssignVar("VAR_4", FLOAT(0.125))
    SetVarToAnotherVarValue("VAR_3", input="VAR_4")
    CallFunction("effect_load", [INT(65535), INT(3041), 'event/evmy00_01_00_00', INT(1)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(540), FLOAT(-5.597999572753906), FLOAT(1.691999912261963), FLOAT(15.090999603271484), INT(0), INT(270), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(540), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(540), LoadVar("VAR_3"), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(540), FLOAT(-5.597999572753906), FLOAT(1.691999912261963), FLOAT(17.406997680664062), INT(0), INT(270), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(540), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(540), LoadVar("VAR_3"), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(540), FLOAT(-5.597999572753906), FLOAT(1.691999912261963), FLOAT(25.342994689941406), INT(0), INT(270), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(540), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(540), LoadVar("VAR_3"), FLOAT(0.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3041), INT(540), INT(128), FLOAT(0.0), INT(-1)])
    CallFunction("effect_set_transform", [INT(65535), INT(540), FLOAT(-5.597999572753906), FLOAT(1.691999912261963), FLOAT(27.38599395751953), INT(0), INT(270), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("effect_set_color", [INT(65535), INT(540), LoadVar("VAR_0"), LoadVar("VAR_1"), LoadVar("VAR_2"), FLOAT(0.0), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(540), LoadVar("VAR_3"), FLOAT(0.0), INT(0)])
    CallFunction("chr_create", [INT(11057), 'chr5400', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11057), 'AniEv40035s'])
    Command("SetAnimation", [INT(11057), INT(2), 'AniAttachE09kmo02'])
    Command("SetAnimation", [INT(11057), INT(2), 'AniEv40035s', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_set_pos", [INT(11057), FLOAT(4.757999420166016), FLOAT(0.5), FLOAT(18.25499725341797), FLOAT(210.39996337890625)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    POP(16)
    Return()
#-------------------------
#original file addr: 0x1cbcb
    set_current_function("RoofTopSetting")
    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.106998443603516), UNDEF(0x0), FLOAT(13.928997039794922), UNDEF(0x0), FLOAT(15.466999053955078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-12.793998718261719), UNDEF(0x0), FLOAT(111.4530029296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 34,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.105998992919922), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = [FLOAT(42.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(1), UNDEF(0x0), INT(5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(30.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.07999998331069946), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions RoofTopSetting

    CallFunction("camera_lookat", [FLOAT(-12.106998443603516), FLOAT(13.928997039794922), FLOAT(15.466999053955078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-12.793998718261719), FLOAT(111.4530029296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(4.105998992919922), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(42.0), INT(0), INT(3), INT(-1)])
    CallFunction("map_change_env", [INT(3)])
    CallFunction("map_set_fog_param", [FLOAT(0.0), FLOAT(0.25), INT(1), INT(5), INT(30), FLOAT(0.19999998807907104), INT(0), FLOAT(100.0), FLOAT(0.0), INT(3)])
    CallFunction("map_set_atomosphere_param", [INT(5), FLOAT(30.0), FLOAT(0.0), INT(1), INT(0), INT(3)])
    CallFunction("map_set_shadow_color", [FLOAT(0.0299999937415123), FLOAT(0.07999998331069946), FLOAT(0.09999999403953552), FLOAT(0.0), INT(3)])
    CallFunction("screen_dof_set_enable", [INT(1)])
    CallFunction("screen_dof_set_blur_level", [INT(1), FLOAT(0.0), INT(3)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cd7e
    set_current_function("ReleaseEffect")
    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3041), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3042), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0)],
    )

#Instructions ReleaseEffect

    CallFunction("effect_release", [INT(65535), INT(3041), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3042), INT(0)])
    CallFunction("effect_release", [INT(65535), INT(3043), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1cdea
    set_current_function("PlayFrame")
    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

#Instructions PlayFrame

    CallFunction("chr_load_animeclip", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [LoadVar("PARAM_2"), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [LoadVar("PARAM_2"), LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_animeclip_speed", [LoadVar("PARAM_2"), INT(0), INT(0)])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ce8b
    set_current_function("EndingCut1")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'AniEv50110', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo04', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv50110', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'AniEv50110', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo04', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv50110', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(40), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut1

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingMorning", [])
    CallFunction("chr_create", [INT(0), 'chr0000_c00', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-22.98199462890625), FLOAT(4.271999359130859), FLOAT(18.37999725341797), FLOAT(0.0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(0), 'AniEv50110'])
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachE00kmo04', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv50110', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(543), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(542), 'Eff_Point1', INT(0), FLOAT(0.25), INT(0), INT(40), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(543), 'Eff_Point2', INT(0), FLOAT(0.25), INT(0), INT(40), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d13b
    set_current_function("EndingCut2")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'AniEv_99_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo04', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_99_01_00_02', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(50), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-19.17499542236328), UNDEF(0x0), FLOAT(4.261999130249023), UNDEF(0x0), FLOAT(14.583000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo02LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-18.53699493408203), UNDEF(0x0), FLOAT(4.2519989013671875), UNDEF(0x0), FLOAT(14.10799789428711), UNDEF(0x0), FLOAT(336.4849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(42.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(42.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'AniEv_99_01_00_02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo04', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv_99_01_00_02', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(70), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(50), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-19.17499542236328), UNDEF(0x0), FLOAT(4.261999130249023), UNDEF(0x0), FLOAT(14.583000183105469), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo02LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-18.53699493408203), UNDEF(0x0), FLOAT(4.2519989013671875), UNDEF(0x0), FLOAT(14.10799789428711), UNDEF(0x0), FLOAT(336.4849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(42.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(42.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut2

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingMorning", [])
    CallFunction("chr_create", [INT(0), 'chr0000_c00', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-22.98199462890625), FLOAT(4.271999359130859), FLOAT(18.37999725341797), FLOAT(0.0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(0), 'AniEv_99_01_00_02'])
    Command("SetAnimation", [INT(0), INT(2), 'AniAttachE00kmo04', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(0), INT(2), 'AniEv_99_01_00_02', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(0), INT(70), INT(0)])
    CallFunction("chr_look_dir", [INT(0), INT(0), INT(50), FLOAT(0.0)])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-19.17499542236328), FLOAT(4.261999130249023), FLOAT(14.583000183105469), FLOAT(0.0)])
    CallFunction("chr_load_animeclip", [INT(1), 'chr5001_m_ev91000', 'ev91000', '', ''])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachE00kmo02LeftHand', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(1), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(1), INT(2), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(1), INT(0), INT(0)])
    CallFunction("chr_create", [INT(116), 'chr5311', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(116), FLOAT(-18.53699493408203), FLOAT(4.2519989013671875), FLOAT(14.10799789428711), FLOAT(336.4849853515625)])
    CallFunction("chr_load_animeclip", [INT(116), 'chrx001_m_ev91000_2', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(116), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(116), INT(2), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(116), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'open1', INT(0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip_frame", ['EV_Office_door', INT(3), INT(0)])
    CallFunction("map_obj_set_animeclip_speed", ['EV_Office_door', INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(543), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(542), 'Eff_Point1', INT(0), FLOAT(0.25), INT(0), FLOAT(42.5), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(543), 'Eff_Point2', INT(0), FLOAT(0.25), INT(0), FLOAT(42.5), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(116)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1d6e4
    set_current_function("EndingCut3")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(76.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#L[3]#M[7]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-21.712997436523438), UNDEF(0x0), FLOAT(4.265998840332031), UNDEF(0x0), FLOAT(16.999000549316406), UNDEF(0x0), FLOAT(331.782958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'AniEv42625', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat1G03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv42625', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[4]#L[3]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-18.59600067138672), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(17.745994567871094), UNDEF(0x0), FLOAT(336.4849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[2]#L[3]#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-20.393997192382812), UNDEF(0x0), FLOAT(4.748998641967773), UNDEF(0x0), FLOAT(17.743995666503906), UNDEF(0x0), FLOAT(86.01797485351562), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(45), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(45), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(76.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#L[3]#M[7]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-21.712997436523438), UNDEF(0x0), FLOAT(4.265998840332031), UNDEF(0x0), FLOAT(16.999000549316406), UNDEF(0x0), FLOAT(331.782958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'AniEv42625', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat1G03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv42625', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[4]#L[3]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-18.59600067138672), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(17.745994567871094), UNDEF(0x0), FLOAT(336.4849853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[2]#L[3]#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-20.393997192382812), UNDEF(0x0), FLOAT(4.748998641967773), UNDEF(0x0), FLOAT(17.743995666503906), UNDEF(0x0), FLOAT(86.01797485351562), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(45), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(45), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut3

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingMorning", [])
    CallFunction("chr_create", [INT(0), 'chr0000_c00', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-22.98199462890625), FLOAT(4.271999359130859), FLOAT(18.37999725341797), FLOAT(76.70700073242188)])
    CallFunction("chr_load_animeclip", [INT(0), 'chr0000_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(0), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(0), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(0), INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#G[1]#L[3]#M[7]#B_0'])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-21.712997436523438), FLOAT(4.265998840332031), FLOAT(16.999000549316406), FLOAT(331.782958984375)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(1), 'AniEv42625'])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachE09eat1G03kag17', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniEv42625', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(1), INT(19), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(1), INT(0), INT(0)])
    CallFunction("chr_face", [INT(1), '#G[4]#L[3]#M[4]#B_0'])
    CallFunction("chr_create", [INT(116), 'chr5311', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(116), FLOAT(-18.59600067138672), FLOAT(4.25), FLOAT(17.745994567871094), FLOAT(336.4849853515625)])
    CallFunction("chr_load_animeclip", [INT(116), 'chrx001_m_ev91000_2', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(116), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(116), INT(3), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(116), INT(0), INT(0)])
    CallFunction("chr_face", [INT(116), '#G[2]#L[3]#M[5]#B_0'])
    CallFunction("chr_create", [INT(59901), 'e00kmo02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-20.393997192382812), FLOAT(4.748998641967773), FLOAT(17.743995666503906), FLOAT(86.01797485351562)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'wait', INT(0), INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(543), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(542), 'Eff_Point1', INT(0), FLOAT(0.25), INT(0), INT(45), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(543), 'Eff_Point2', INT(0), FLOAT(0.25), INT(0), INT(45), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(116)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1dcce
    set_current_function("EndingCut4")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(76.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[3]#L[0]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-20.59099578857422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo02LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[1]#L[0]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-21.685997009277344), UNDEF(0x0), FLOAT(4.296998977661133), UNDEF(0x0), FLOAT(17.294998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[2]#L[0]#M[5]#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat21', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.072998046875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.264999389648438), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(47.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(47.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_c00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.37999725341797), UNDEF(0x0), FLOAT(76.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[3]#L[0]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-20.59099578857422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE00kmo02LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[1]#L[0]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-21.685997009277344), UNDEF(0x0), FLOAT(4.296998977661133), UNDEF(0x0), FLOAT(17.294998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[2]#L[0]#M[5]#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat21', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.072998046875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.264999389648438), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(47.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(47.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut4

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingMorning", [])
    CallFunction("chr_create", [INT(0), 'chr0000_c00', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-22.98199462890625), FLOAT(4.271999359130859), FLOAT(18.37999725341797), FLOAT(76.70700073242188)])
    CallFunction("chr_load_animeclip", [INT(0), 'chr0000_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(0), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(0), INT(4), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(0), INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#G[3]#L[0]#M[4]#B_0'])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-20.59099578857422), FLOAT(4.271999359130859), FLOAT(18.11499786376953), FLOAT(270.0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachE00kmo02LeftHand', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_load_animeclip", [INT(1), 'chr5001_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(1), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(1), INT(4), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(1), INT(0), INT(0)])
    CallFunction("chr_face", [INT(1), '#G[1]#L[0]#M[4]#B_0'])
    CallFunction("chr_create", [INT(116), 'chr5311', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(116), FLOAT(-21.685997009277344), FLOAT(4.296998977661133), FLOAT(17.294998168945312), FLOAT(0.0)])
    CallFunction("chr_load_animeclip", [INT(116), 'chrx001_m_ev91000_2', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(116), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(116), INT(4), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(116), INT(0), INT(0)])
    CallFunction("chr_face", [INT(116), '#G[2]#L[0]#M[5]#B[7]'])
    CallFunction("chr_create", [INT(59901), 'e09eat21', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-22.072998046875), FLOAT(4.781999588012695), FLOAT(18.264999389648438), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'wait', INT(0), INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(543), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(542), 'Eff_Point1', INT(0), FLOAT(0.25), INT(0), FLOAT(47.5), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(543), 'Eff_Point2', INT(0), FLOAT(0.25), INT(0), FLOAT(47.5), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(116)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1e2d4
    set_current_function("EndingCut5")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.986000061035156), UNDEF(0x0), FLOAT(90.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-22.951995849609375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.843994140625), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo06', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo39LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-20.30699920654297), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(19.904998779296875), UNDEF(0x0), FLOAT(239.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23b', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'chr5327', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-20.511993408203125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.858993530273438), UNDEF(0x0), FLOAT(268.31591796875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[9]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), 'chr5313', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-20.611000061035156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.031997680664062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), 'AniEvGyuRyoteSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat21', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.173995971679688), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(55), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(55), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.98199462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.986000061035156), UNDEF(0x0), FLOAT(90.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-22.951995849609375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.843994140625), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo06', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo39LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-20.30699920654297), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(19.904998779296875), UNDEF(0x0), FLOAT(239.7869873046875), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23b', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'chr5327', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-20.511993408203125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.858993530273438), UNDEF(0x0), FLOAT(268.31591796875), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[9]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), 'chr5313', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-20.611000061035156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.031997680664062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), 'AniEvGyuRyoteSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat21', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.173995971679688), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(55), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(55), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.75), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut5

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingMorning", [])
    CallFunction("chr_create", [INT(0), 'chr0000', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-22.98199462890625), FLOAT(4.271999359130859), FLOAT(17.986000061035156), FLOAT(90.70700073242188)])
    CallFunction("chr_load_animeclip", [INT(0), 'chr0000_m_ev91000', 'ev91000', '', ''])
    Command("SetAnimation", [INT(0), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(0), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(0), INT(5), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(0), INT(0), INT(0)])
    CallFunction("chr_face", [INT(0), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0'])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-22.951995849609375), FLOAT(4.271999359130859), FLOAT(18.843994140625), FLOAT(90.0)])
    Command("SetAnimation", [INT(1), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachE09kmo06', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(1), INT(2), 'AniAttachE09kmo39LeftHand', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_load_animeclip", [INT(1), 'chr5001_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(1), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(1), INT(5), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(1), INT(0), INT(0)])
    CallFunction("chr_face", [INT(1), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0'])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-20.30699920654297), FLOAT(4.271999359130859), FLOAT(19.904998779296875), FLOAT(239.7869873046875)])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachE09eat23b', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachG03kag17LeftHand', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_load_animeclip", [INT(6), 'chr5005_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(6), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(6), INT(5), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(6), INT(0), INT(0)])
    CallFunction("chr_create", [INT(169), 'chr5327', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-20.511993408203125), FLOAT(4.271999359130859), FLOAT(18.858993530273438), FLOAT(268.31591796875)])
    CallFunction("chr_load_animeclip", [INT(169), 'chrx001_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(169), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(169), INT(5), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(169), INT(0), INT(0)])
    CallFunction("chr_face", [INT(169), '#G[1]#g[1]#L[0]#l[0]#M[9]#B_0'])
    CallFunction("chr_create", [INT(121), 'chr5313', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-20.611000061035156), FLOAT(4.271999359130859), FLOAT(18.031997680664062), FLOAT(270.0)])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(121), 'AniEvGyuRyoteSitLoop'])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvGyuRyoteSitLoop', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_create", [INT(59901), 'e09eat21', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-22.173995971679688), FLOAT(4.781999588012695), FLOAT(18.0), FLOAT(270.0)])
    CallFunction("chr_create", [INT(59902), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59902), FLOAT(-21.45599365234375), FLOAT(4.781999588012695), FLOAT(18.11499786376953), FLOAT(273.6629638671875)])
    CallFunction("chr_create", [INT(59903), 'e00kmo02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-22.204994201660156), FLOAT(5.022998809814453), FLOAT(21.136993408203125), FLOAT(36.29798889160156)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'wait', INT(0), INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(543), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(542), 'Eff_Point1', INT(0), FLOAT(0.25), INT(0), INT(55), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(543), 'Eff_Point2', INT(0), FLOAT(0.25), INT(0), INT(55), INT(0), INT(0), INT(1), FLOAT(0.75), INT(1), INT(3), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(121)])
    CallFunction("chr_release", [INT(169)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1ec3f
    set_current_function("EndingCut6")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'chr5327', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(16384), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), 'chr5313', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(169), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-19.376998901367188), UNDEF(0x0), FLOAT(4.261999130249023), UNDEF(0x0), FLOAT(14.375), UNDEF(0x0), FLOAT(136.04998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-18.804000854492188), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.45199966430664), UNDEF(0x0), FLOAT(146.1259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-18.093994140625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(12.35799789428711), UNDEF(0x0), FLOAT(46.592987060546875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-18.756996154785156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(14.544998168945312), UNDEF(0x0), FLOAT(155.11700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-21.191993713378906), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.858993530273438), UNDEF(0x0), FLOAT(131.89495849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat21', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.173995971679688), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-21.4739990234375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.958999633789062), UNDEF(0x0), FLOAT(249.282958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 23,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), 'chr5327', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(169), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), INT(16384), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), 'chr5313', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(121), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(169), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-19.376998901367188), UNDEF(0x0), FLOAT(4.261999130249023), UNDEF(0x0), FLOAT(14.375), UNDEF(0x0), FLOAT(136.04998779296875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), FLOAT(-18.804000854492188), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.45199966430664), UNDEF(0x0), FLOAT(146.1259765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), FLOAT(-18.093994140625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(12.35799789428711), UNDEF(0x0), FLOAT(46.592987060546875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-18.756996154785156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(14.544998168945312), UNDEF(0x0), FLOAT(155.11700439453125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-21.191993713378906), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.858993530273438), UNDEF(0x0), FLOAT(131.89495849609375), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat21', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.173995971679688), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-21.4739990234375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.958999633789062), UNDEF(0x0), FLOAT(249.282958984375), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(542), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(3043), UNDEF(0x0), INT(543), UNDEF(0x0), INT(128), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(542), UNDEF(0x0), 'Eff_Point1', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(543), UNDEF(0x0), 'Eff_Point2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), INT(0), UNDEF(0x0), INT(60), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6499998569488525), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(65535), UNDEF(0x0), INT(541), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut6

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingMorning", [])
    CallFunction("chr_create", [INT(0), 'chr0000', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(0), INT(2), 'AniEvWalk', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(0), INT(18), INT(0)])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_load_animeclip", [INT(1), 'chr5001_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_set_dynamic_bone_influence", [INT(1), FLOAT(0.0), INT(0), '', INT(0)])
    CallFunction("chr_play_animeclip", [INT(1), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(1), INT(6), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(1), INT(0), INT(0)])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip", [INT(6), 'chr5005_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(6), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(6), INT(6), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(6), INT(0), INT(0)])
    CallFunction("chr_create", [INT(169), 'chr5327', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(169), INT(2), 'AniWait', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_look_chr", [INT(169), INT(0), INT(0)])
    CallFunction("chr_set_flag", [INT(169), INT(16384)])
    CallFunction("chr_create", [INT(121), 'chr5313', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(121), INT(2), 'AniEvWalk', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_look_chr", [INT(0), INT(169), INT(0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-19.376998901367188), FLOAT(4.261999130249023), FLOAT(14.375), FLOAT(136.04998779296875)])
    CallFunction("chr_set_pos", [INT(121), FLOAT(-18.804000854492188), FLOAT(4.271999359130859), FLOAT(13.45199966430664), FLOAT(146.1259765625)])
    CallFunction("chr_set_pos", [INT(169), FLOAT(-18.093994140625), FLOAT(4.271999359130859), FLOAT(12.35799789428711), FLOAT(46.592987060546875)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-18.756996154785156), FLOAT(4.271999359130859), FLOAT(14.544998168945312), FLOAT(155.11700439453125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-21.191993713378906), FLOAT(4.271999359130859), FLOAT(16.858993530273438), FLOAT(131.89495849609375)])
    CallFunction("chr_create", [INT(59901), 'e09eat21', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-22.173995971679688), FLOAT(4.781999588012695), FLOAT(18.0), FLOAT(270.0)])
    CallFunction("chr_create", [INT(59902), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59902), FLOAT(-21.45599365234375), FLOAT(4.781999588012695), FLOAT(18.11499786376953), FLOAT(273.6629638671875)])
    CallFunction("chr_create", [INT(59904), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-21.4739990234375), FLOAT(4.781999588012695), FLOAT(18.958999633789062), FLOAT(249.282958984375)])
    CallFunction("chr_create", [INT(59903), 'e00kmo02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-22.204994201660156), FLOAT(5.022998809814453), FLOAT(21.136993408203125), FLOAT(36.29798889160156)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'open1', INT(0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip_frame", ['EV_Office_door', INT(3), INT(0)])
    CallFunction("map_obj_set_animeclip_speed", ['EV_Office_door', INT(0), INT(0)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(542), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_play", [INT(65535), INT(3043), INT(543), INT(128), FLOAT(5.0), INT(-1)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(542), 'Eff_Point1', INT(0), FLOAT(0.25), INT(0), INT(60), INT(0), INT(0), INT(1), FLOAT(0.6499998569488525), INT(1), INT(3), INT(0)])
    CallFunction("effect_attach_maya_scene_node", [INT(65535), INT(543), 'Eff_Point2', INT(0), FLOAT(0.25), INT(0), INT(60), INT(0), INT(0), INT(1), FLOAT(0.6499998569488525), INT(1), INT(3), INT(0)])
    CallFunction("effect_set_alpha", [INT(65535), INT(541), FLOAT(0.5), FLOAT(0.0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(121)])
    CallFunction("chr_release", [INT(169)])
    CallFunction("ReleaseEffect", [])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1f4da
    set_current_function("EndingCut7")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L[1]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[3]#L_0#M[Y]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[4]#L[1]#M[U]#B_0#l[6#0x]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'AniEvCraft03_02Loop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft03_02Loop', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-21.56800079345703), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.722999572753906), UNDEF(0x0), FLOAT(30.753997802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-20.33599853515625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.620994567871094), UNDEF(0x0), FLOAT(4.442998886108398), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-19.0), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.953998565673828), UNDEF(0x0), FLOAT(342.2130126953125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-18.563995361328125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.204994201660156), UNDEF(0x0), FLOAT(275.10595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-18.461997985839844), UNDEF(0x0), FLOAT(5.745998382568359), UNDEF(0x0), FLOAT(13.20199966430664), UNDEF(0x0), FLOAT(331.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.826995849609375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(14.939998626708984), UNDEF(0x0), FLOAT(350.5089111328125), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L[1]#M[4]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[3]#L_0#M[Y]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo01', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[4]#L[1]#M[U]#B_0#l[6#0x]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'AniEvCraft03_02Loop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft03_02Loop', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-21.56800079345703), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.722999572753906), UNDEF(0x0), FLOAT(30.753997802734375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-20.33599853515625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.620994567871094), UNDEF(0x0), FLOAT(4.442998886108398), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-19.0), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.953998565673828), UNDEF(0x0), FLOAT(342.2130126953125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-18.563995361328125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.204994201660156), UNDEF(0x0), FLOAT(275.10595703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-18.461997985839844), UNDEF(0x0), FLOAT(5.745998382568359), UNDEF(0x0), FLOAT(13.20199966430664), UNDEF(0x0), FLOAT(331.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.826995849609375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(14.939998626708984), UNDEF(0x0), FLOAT(350.5089111328125), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut7

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingNoon", [])
    CallFunction("chr_create", [INT(3), 'chr0002', '', or1(INT(16), INT(4))])
    CallFunction("chr_load_animeclip", [INT(3), 'chr0002_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(3), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(3), INT(7), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(3), INT(0), INT(0)])
    CallFunction("chr_face", [INT(3), '#G[0]#L[1]#M[4]#B_0'])
    CallFunction("chr_create", [INT(2), 'chr5003', '', or1(INT(16), INT(4))])
    CallFunction("chr_load_animeclip", [INT(2), 'chr5003_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(2), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(2), INT(7), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(2), INT(0), INT(0)])
    CallFunction("chr_face", [INT(2), '#G[3]#L_0#M[Y]#B_0'])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip", [INT(6), 'chr5005_m_ev91000', 'ev91000', '', ''])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachE09kmo01', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_play_animeclip", [INT(6), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(6), INT(7), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(6), INT(0), INT(0)])
    CallFunction("chr_create", [INT(4), 'chr0004', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip", [INT(4), 'chr0004_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(4), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(4), INT(7), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(4), INT(0), INT(0)])
    CallFunction("chr_face", [INT(4), '#G[4]#L[1]#M[U]#B_0#l[6#0x]'])
    CallFunction("chr_create", [INT(65), 'rob0001', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65), 'AniEvCraft03_02Loop'])
    Command("SetAnimation", [INT(65), INT(2), 'AniEvCraft03_02Loop', INT(0), INT(1), INT(0)])
    CallFunction("chr_create", [INT(64), 'rob0000', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(64), INT(2), 'AniEvWait', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-21.56800079345703), FLOAT(4.271999359130859), FLOAT(16.722999572753906), FLOAT(30.753997802734375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-20.33599853515625), FLOAT(4.271999359130859), FLOAT(18.620994567871094), FLOAT(4.442998886108398)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-19.0), FLOAT(4.271999359130859), FLOAT(13.953998565673828), FLOAT(342.2130126953125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-18.563995361328125), FLOAT(4.271999359130859), FLOAT(18.204994201660156), FLOAT(275.10595703125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-18.461997985839844), FLOAT(5.745998382568359), FLOAT(13.20199966430664), FLOAT(331.614990234375)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-18.826995849609375), FLOAT(4.271999359130859), FLOAT(14.939998626708984), FLOAT(350.5089111328125)])
    CallFunction("chr_create", [INT(59903), 'e00kmo02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-22.204994201660156), FLOAT(5.022998809814453), FLOAT(21.136993408203125), FLOAT(36.29798889160156)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'open1', INT(0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip_frame", ['EV_Office_door', INT(3), INT(0)])
    CallFunction("map_obj_set_animeclip_speed", ['EV_Office_door', INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(2)])
    CallFunction("chr_release", [INT(3)])
    CallFunction("chr_release", [INT(4)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(64)])
    CallFunction("chr_release", [INT(65)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1fc66
    set_current_function("EndingCut8")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'AniEvSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSitKuzusi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[2]#L_0#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[0]#L[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE10eat15', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[U]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-22.005996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.722999572753906), UNDEF(0x0), FLOAT(1.6399998664855957), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-20.41199493408203), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.620994567871094), UNDEF(0x0), FLOAT(272.8829345703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-23.018997192382812), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.136993408203125), UNDEF(0x0), FLOAT(88.18099975585938), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-23.08099365234375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(21.610000610351562), UNDEF(0x0), FLOAT(165.14300537109375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-22.742996215820312), UNDEF(0x0), FLOAT(4.5019989013671875), UNDEF(0x0), FLOAT(18.177993774414062), UNDEF(0x0), FLOAT(88.35598754882812), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-18.490997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.8489990234375), UNDEF(0x0), FLOAT(356.29296875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(114), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(114), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'AniEvSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSitKuzusi', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[2]#L_0#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[0]#L[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvBtlWaitAction', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(44), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE10eat15', UNDEF(0x0)],
    )

    add_struct(
	id = 45,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), 'ev91000', UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'ev91000', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[U]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-22.005996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.722999572753906), UNDEF(0x0), FLOAT(1.6399998664855957), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-20.41199493408203), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.620994567871094), UNDEF(0x0), FLOAT(272.8829345703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-23.018997192382812), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.136993408203125), UNDEF(0x0), FLOAT(88.18099975585938), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-23.08099365234375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(21.610000610351562), UNDEF(0x0), FLOAT(165.14300537109375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-22.742996215820312), UNDEF(0x0), FLOAT(4.5019989013671875), UNDEF(0x0), FLOAT(18.177993774414062), UNDEF(0x0), FLOAT(88.35598754882812), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-18.490997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.8489990234375), UNDEF(0x0), FLOAT(356.29296875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(114), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(114), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut8

    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingNoon", [])
    CallFunction("chr_create", [INT(3), 'chr0002', '', or1(INT(16), INT(4))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(3), 'AniEvSitKuzusi'])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvSitKuzusi', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_create", [INT(2), 'chr5003', '', or1(INT(16), INT(4))])
    CallFunction("chr_load_animeclip", [INT(2), 'chr5003_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(2), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(2), INT(8), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(2), INT(0), INT(0)])
    CallFunction("chr_face", [INT(2), '#G[2]#L_0#M[5]#B_0'])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(6), 'AniEvKeyboardSitKeep'])
    Command("SetAnimation", [INT(6), INT(2), 'AniEvKeyboardSitKeep', INT(-1), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(4), 'chr0004', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(4), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_load_animeclip", [INT(4), 'chr0004_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(4), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(4), INT(8), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(4), INT(0), INT(0)])
    CallFunction("chr_face", [INT(4), '#G[0]#L[1]#M_0#B_0'])
    CallFunction("chr_create", [INT(65), 'rob0001', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65), 'AniEvWait4'])
    Command("SetAnimation", [INT(65), INT(2), 'AniEvWait4', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(64), 'rob0000', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(64), 'AniEvBtlWaitAction'])
    Command("SetAnimation", [INT(64), INT(2), 'AniEvBtlWaitAction', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(64), INT(44), INT(0)])
    CallFunction("chr_create", [INT(114), 'chr5310', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(114), INT(2), 'AniAttachE10eat15'])
    CallFunction("chr_load_animeclip", [INT(114), 'chrx001_m_ev91000', 'ev91000', '', ''])
    CallFunction("chr_play_animeclip", [INT(114), 'ev91000', FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(114), INT(8), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(114), INT(0), INT(0)])
    CallFunction("chr_face", [INT(114), '#G[0]#L_0#M[U]#B_0'])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-22.005996704101562), FLOAT(4.271999359130859), FLOAT(16.722999572753906), FLOAT(1.6399998664855957)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-20.41199493408203), FLOAT(4.271999359130859), FLOAT(18.620994567871094), FLOAT(272.8829345703125)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-23.018997192382812), FLOAT(4.271999359130859), FLOAT(18.136993408203125), FLOAT(88.18099975585938)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-23.08099365234375), FLOAT(4.271999359130859), FLOAT(21.610000610351562), FLOAT(165.14300537109375)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-22.742996215820312), FLOAT(4.5019989013671875), FLOAT(18.177993774414062), FLOAT(88.35598754882812)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-18.06999969482422), FLOAT(4.271999359130859), FLOAT(17.7449951171875), FLOAT(270.1619873046875)])
    CallFunction("chr_set_pos", [INT(114), FLOAT(-18.490997314453125), FLOAT(4.271999359130859), FLOAT(13.8489990234375), FLOAT(356.29296875)])
    CallFunction("chr_look_chr", [INT(3), INT(114), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(114), INT(0)])
    CallFunction("chr_look_chr", [INT(114), INT(2), INT(0)])
    CallFunction("chr_create", [INT(59903), 'e00kmo02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-22.204994201660156), FLOAT(5.022998809814453), FLOAT(21.136993408203125), FLOAT(36.29798889160156)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'open1', INT(0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip_frame", ['EV_Office_door', INT(4), INT(0)])
    CallFunction("map_obj_set_animeclip_speed", ['EV_Office_door', INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(2)])
    CallFunction("chr_release", [INT(3)])
    CallFunction("chr_release", [INT(4)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(64)])
    CallFunction("chr_release", [INT(65)])
    CallFunction("chr_release", [INT(114)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2050e
    set_current_function("EndingCut9")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), 'chr5117_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), 'chr5117_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#G[7]#L_7#M_4#B_1', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Stole01', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-22.85399627685547), UNDEF(0x0), FLOAT(5.052000045776367), UNDEF(0x0), FLOAT(19.14299774169922), UNDEF(0x0), FLOAT(76.2249755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(59903), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 26,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(65), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait4', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), 'chr5117_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), 'chr5117_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), '#G[7]#L_7#M_4#B_1', UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), 'Stole01', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), FLOAT(-22.85399627685547), UNDEF(0x0), FLOAT(5.052000045776367), UNDEF(0x0), FLOAT(19.14299774169922), UNDEF(0x0), FLOAT(76.2249755859375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.204994201660156), UNDEF(0x0), FLOAT(5.022998809814453), UNDEF(0x0), FLOAT(21.136993408203125), UNDEF(0x0), FLOAT(36.29798889160156), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), INT(59903), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), INT(12), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut9

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(9))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingNoon", [])
    CallFunction("chr_create", [INT(65), 'rob0001', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(65), 'AniEvWait4'])
    Command("SetAnimation", [INT(65), INT(2), 'AniEvWait4', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(12), 'chr5117_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(12), 'chr5117_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(12), '#G[7]#L_7#M_4#B_1'])
    CallFunction("chr_set_dynamic_bone_influence", [INT(12), FLOAT(0.0), FLOAT(0.0), 'Stole01', INT(0)])
    CallFunction("chr_set_pos", [INT(12), FLOAT(-22.85399627685547), FLOAT(5.052000045776367), FLOAT(19.14299774169922), FLOAT(76.2249755859375)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-18.06999969482422), FLOAT(4.271999359130859), FLOAT(17.7449951171875), FLOAT(270.1619873046875)])
    CallFunction("chr_create", [INT(59903), 'e00kmo02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-22.204994201660156), FLOAT(5.022998809814453), FLOAT(21.136993408203125), FLOAT(36.29798889160156)])
    CallFunction("chr_look_chr", [INT(12), INT(59903), INT(0)])
    CallFunction("chr_look_chr", [INT(65), INT(12), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'wait', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(12)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2081d
    set_current_function("EndingCut10")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'AniEvGyuSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuSitLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(-0.019999995827674866), UNDEF(0x0), FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(0.01499999687075615), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[2]#L_0#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[0]#L[6]#M[3]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'AniEv41555', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv41555', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L[3]#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[U]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chr0310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0), 'chr0318', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(130), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat11LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(130), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat35', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0), 'chrx000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0), 'chr0716_c02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11053), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11053), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'chr0510a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'chr5513b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0), 'chr0503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15032), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0), 'chr0501', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15033), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'chr0500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'AniEvRyoteAtamaSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'chr5400', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-10.919998168945312), UNDEF(0x0), FLOAT(1.621999740600586), UNDEF(0x0), FLOAT(21.003997802734375), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-10.166000366210938), UNDEF(0x0), FLOAT(1.7149996757507324), UNDEF(0x0), FLOAT(21.27399444580078), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-10.419998168945312), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(23.599998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-7.696998596191406), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(18.597000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-10.275997161865234), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(23.35199737548828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.479999542236328), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(25.208999633789062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.669998168945312), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.563995361328125), UNDEF(0x0), FLOAT(263.6019287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.70199966430664), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.534996032714844), UNDEF(0x0), FLOAT(260.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.685997009277344), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.729995727539062), UNDEF(0x0), FLOAT(263.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-10.58599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.322998046875), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-13.410999298095703), UNDEF(0x0), FLOAT(1.3189997673034668), UNDEF(0x0), FLOAT(25.295997619628906), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-13.512996673583984), UNDEF(0x0), FLOAT(0.4429999589920044), UNDEF(0x0), FLOAT(25.358993530273438), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-9.137996673583984), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.316993713378906), UNDEF(0x0), FLOAT(280.27099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), FLOAT(-16.313995361328125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.274993896484375), UNDEF(0x0), FLOAT(80.86599731445312), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0), FLOAT(-9.150997161865234), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.9219970703125), UNDEF(0x0), FLOAT(243.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0), FLOAT(-8.552997589111328), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(17.735000610351562), UNDEF(0x0), FLOAT(21.94499969482422), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), FLOAT(-8.743000030517578), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(19.245994567871094), UNDEF(0x0), FLOAT(135.69598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), FLOAT(-8.08599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(27.071998596191406), UNDEF(0x0), FLOAT(171.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-10.683998107910156), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.727996826171875), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0), FLOAT(-12.562000274658203), UNDEF(0x0), FLOAT(0.27199995517730713), UNDEF(0x0), FLOAT(24.77399444580078), UNDEF(0x0), FLOAT(66.8079833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0), FLOAT(-11.088996887207031), UNDEF(0x0), FLOAT(0.27199995517730713), UNDEF(0x0), FLOAT(25.279998779296875), UNDEF(0x0), FLOAT(240.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'AniEvGyuSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuSitLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(-0.019999995827674866), UNDEF(0x0), FLOAT(-0.003999998793005943), UNDEF(0x0), FLOAT(0.01499999687075615), UNDEF(0x0), INT(120), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[2]#L_0#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[0]#L[6]#M[3]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'AniEv41555', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv41555', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L[3]#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[U]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chr0310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0), 'chr0318', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(130), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat11LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(130), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat35', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0), 'chrx000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0), 'chr0716_c02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11053), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11053), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'chr0510a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'chr5513b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0), 'chr0503', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15032), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitTalk2', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0), 'chr0501', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15033), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'chr0500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), 'AniEvRyoteAtamaSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'chr5400', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09kmo02', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11057), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv40035s', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-10.919998168945312), UNDEF(0x0), FLOAT(1.621999740600586), UNDEF(0x0), FLOAT(21.003997802734375), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-10.166000366210938), UNDEF(0x0), FLOAT(1.7149996757507324), UNDEF(0x0), FLOAT(21.27399444580078), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-10.419998168945312), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(23.599998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-7.696998596191406), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(18.597000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-10.275997161865234), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(23.35199737548828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.479999542236328), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(25.208999633789062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.669998168945312), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.563995361328125), UNDEF(0x0), FLOAT(263.6019287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.70199966430664), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.534996032714844), UNDEF(0x0), FLOAT(260.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.685997009277344), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.729995727539062), UNDEF(0x0), FLOAT(263.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-10.58599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.322998046875), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-13.410999298095703), UNDEF(0x0), FLOAT(1.3189997673034668), UNDEF(0x0), FLOAT(25.295997619628906), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-13.512996673583984), UNDEF(0x0), FLOAT(0.4429999589920044), UNDEF(0x0), FLOAT(25.358993530273438), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-9.137996673583984), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.316993713378906), UNDEF(0x0), FLOAT(280.27099609375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), FLOAT(-16.313995361328125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.274993896484375), UNDEF(0x0), FLOAT(80.86599731445312), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0), FLOAT(-9.150997161865234), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.9219970703125), UNDEF(0x0), FLOAT(243.6199951171875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0), FLOAT(-8.552997589111328), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(17.735000610351562), UNDEF(0x0), FLOAT(21.94499969482422), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), FLOAT(-8.743000030517578), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(19.245994567871094), UNDEF(0x0), FLOAT(135.69598388671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), FLOAT(-8.08599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(27.071998596191406), UNDEF(0x0), FLOAT(171.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-10.683998107910156), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.727996826171875), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0), FLOAT(-12.562000274658203), UNDEF(0x0), FLOAT(0.27199995517730713), UNDEF(0x0), FLOAT(24.77399444580078), UNDEF(0x0), FLOAT(66.8079833984375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0), FLOAT(-11.088996887207031), UNDEF(0x0), FLOAT(0.27199995517730713), UNDEF(0x0), FLOAT(25.279998779296875), UNDEF(0x0), FLOAT(240.614990234375), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), INT(130), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15003), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(130), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15032), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15033), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut10

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(10))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("MomaltSetting", [])
    CallFunction("chr_create", [INT(3), 'chr0002', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachE09eat10'])
    CallFunction("PlayFrame", [INT(3), 'chr0002_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(3), '#G[0]#L_0#M_0#B_7'])
    CallFunction("chr_create", [INT(2), 'chr5003', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachE09eat10'])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(2), 'AniEvGyuSitLoop'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGyuSitLoop', INT(-1), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_attach_set_offset", [INT(2), INT(2), FLOAT(-0.019999995827674866), FLOAT(-0.003999998793005943), FLOAT(0.01499999687075615), INT(120), INT(0), INT(90), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(2), '#G[2]#L_0#M[5]#B_0'])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachG03kag17'])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachG03kag17LeftHand'])
    CallFunction("PlayFrame", [INT(6), 'chr5005_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(4), 'chr0004', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(4), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("PlayFrame", [INT(4), 'chr0004_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(4), '#G[0]#L[6]#M[3]#B_0'])
    CallFunction("chr_create", [INT(64), 'rob0000', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(64), 'AniEv41555'])
    Command("SetAnimation", [INT(64), INT(2), 'AniEv41555', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(64), INT(62), INT(0)])
    CallFunction("chr_set_color", [INT(64), FLOAT(1.25), FLOAT(1.25), FLOAT(1.25), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(116), 'chr5311', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(116), 'chrx001_m_ev91000_2', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(116), '#G[0]#L[3]#M[5]#B_0'])
    CallFunction("chr_create", [INT(114), 'chr5310', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(114), INT(2), 'AniAttachG03kag17', INT(-1), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("PlayFrame", [INT(114), 'chrx001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(114), '#G[0]#L_0#M[U]#B_0'])
    CallFunction("chr_create", [INT(115), 'chr0310', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(115), 'AniEvUdegumiLoop'])
    Command("SetAnimation", [INT(115), INT(2), 'AniEvUdegumiLoop', INT(-1), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(130), 'chr0318', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(130), INT(2), 'AniAttachE09eat11LeftHand'])
    Command("SetAnimation", [INT(130), INT(2), 'AniAttachE09eat35'])
    CallFunction("PlayFrame", [INT(130), 'chrx000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(11053), 'chr0716_c02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11053), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11053), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11053), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(11077), 'chr0510a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11077), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11077), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11077), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(11078), 'chr5513b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11078), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11078), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11078), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15032), 'chr0503', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15032), 'AniMobSitTalk2'])
    Command("SetAnimation", [INT(15032), INT(2), 'AniMobSitTalk2', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15033), 'chr0501', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15033), 'AniMobSitKuzusi'])
    Command("SetAnimation", [INT(15033), INT(2), 'AniMobSitKuzusi', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15002), 'chr5500b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15002), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(15002), INT(2), 'AniAttachCup'])
    Command("SetAnimation", [INT(15002), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15003), 'chr0500b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15003), 'AniEvRyoteAtamaSitLoop'])
    Command("SetAnimation", [INT(15003), INT(2), 'AniEvRyoteAtamaSitLoop', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(11057), 'chr5400', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11057), 'AniEv40035s'])
    Command("SetAnimation", [INT(11057), INT(2), 'AniAttachE09kmo02'])
    Command("SetAnimation", [INT(11057), INT(2), 'AniEv40035s', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(59904), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59905), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59909), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59910), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59911), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59912), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59906), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59907), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59908), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-10.919998168945312), FLOAT(1.621999740600586), FLOAT(21.003997802734375), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-10.166000366210938), FLOAT(1.7149996757507324), FLOAT(21.27399444580078), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-10.419998168945312), FLOAT(1.0329999923706055), FLOAT(23.599998474121094), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59907), FLOAT(-7.696998596191406), FLOAT(1.0399999618530273), FLOAT(18.597000122070312), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59908), FLOAT(-8.37099838256836), FLOAT(1.0319995880126953), FLOAT(18.871994018554688), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59909), FLOAT(-10.275997161865234), FLOAT(1.0069999694824219), FLOAT(23.35199737548828), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59910), FLOAT(-9.569999694824219), FLOAT(1.0239996910095215), FLOAT(23.74799346923828), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59911), FLOAT(-12.17599868774414), FLOAT(1.0069999694824219), FLOAT(25.099998474121094), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59912), FLOAT(-11.479999542236328), FLOAT(1.0239996910095215), FLOAT(25.208999633789062), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-14.669998168945312), FLOAT(0.25), FLOAT(23.563995361328125), FLOAT(263.6019287109375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-14.70199966430664), FLOAT(0.25), FLOAT(24.534996032714844), FLOAT(260.5009765625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.685997009277344), FLOAT(0.25), FLOAT(22.729995727539062), FLOAT(263.0499267578125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-10.58599853515625), FLOAT(0.25), FLOAT(21.322998046875), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-13.410999298095703), FLOAT(1.3189997673034668), FLOAT(25.295997619628906), FLOAT(300.0)])
    CallFunction("chr_set_pos", [INT(116), FLOAT(-13.512996673583984), FLOAT(0.4429999589920044), FLOAT(25.358993530273438), FLOAT(300.0)])
    CallFunction("chr_set_pos", [INT(114), FLOAT(-9.137996673583984), FLOAT(0.25), FLOAT(23.316993713378906), FLOAT(280.27099609375)])
    CallFunction("chr_set_pos", [INT(115), FLOAT(-16.313995361328125), FLOAT(0.25), FLOAT(23.274993896484375), FLOAT(80.86599731445312)])
    CallFunction("chr_set_pos", [INT(130), FLOAT(-9.150997161865234), FLOAT(0.25), FLOAT(23.9219970703125), FLOAT(243.6199951171875)])
    CallFunction("chr_set_pos", [INT(11053), FLOAT(-8.552997589111328), FLOAT(0.25), FLOAT(17.735000610351562), FLOAT(21.94499969482422)])
    CallFunction("chr_set_pos", [INT(11077), FLOAT(-8.743000030517578), FLOAT(0.25), FLOAT(19.245994567871094), FLOAT(135.69598388671875)])
    CallFunction("chr_set_pos", [INT(11078), FLOAT(-8.08599853515625), FLOAT(0.25), FLOAT(27.071998596191406), FLOAT(171.136962890625)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-10.683998107910156), FLOAT(0.25), FLOAT(18.727996826171875), FLOAT(211.34197998046875)])
    CallFunction("chr_set_pos", [INT(15003), FLOAT(-11.786998748779297), FLOAT(0.25), FLOAT(18.09600067138672), FLOAT(87.46798706054688)])
    CallFunction("chr_set_pos", [INT(15032), FLOAT(-12.562000274658203), FLOAT(0.27199995517730713), FLOAT(24.77399444580078), FLOAT(66.8079833984375)])
    CallFunction("chr_set_pos", [INT(15033), FLOAT(-11.088996887207031), FLOAT(0.27199995517730713), FLOAT(25.279998779296875), FLOAT(240.614990234375)])
    CallFunction("chr_look_chr", [INT(114), INT(130), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Montmart_door', 'open2', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(2)])
    CallFunction("chr_release", [INT(3)])
    CallFunction("chr_release", [INT(4)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(64)])
    CallFunction("chr_release", [INT(114)])
    CallFunction("chr_release", [INT(115)])
    CallFunction("chr_release", [INT(11053)])
    CallFunction("chr_release", [INT(11077)])
    CallFunction("chr_release", [INT(11078)])
    CallFunction("chr_release", [INT(11057)])
    CallFunction("chr_release", [INT(15002)])
    CallFunction("chr_release", [INT(15003)])
    CallFunction("chr_release", [INT(130)])
    CallFunction("chr_release", [INT(15032)])
    CallFunction("chr_release", [INT(15033)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x21aa7
    set_current_function("EndingCut11")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[5]#L_0#M[V]#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat20', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[0]#L[6]#M[3]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#G[2]#L_7#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L_0#M[V]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[3]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chr0310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04a', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04aLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chrx000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'chr0510a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'chr5513b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-8.316997528076172), UNDEF(0x0), FLOAT(1.0289998054504395), UNDEF(0x0), FLOAT(18.222000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-8.16299819946289), UNDEF(0x0), FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(26.51599884033203), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-8.4219970703125), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(25.906997680664062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-8.060997009277344), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(18.093994140625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-8.09499740600586), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.891998291015625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.614997863769531), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(24.992996215820312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.669998168945312), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.399993896484375), UNDEF(0x0), FLOAT(263.6019287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.615997314453125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.534996032714844), UNDEF(0x0), FLOAT(260.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.685997009277344), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.729995727539062), UNDEF(0x0), FLOAT(263.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.557998657226562), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(25.888999938964844), UNDEF(0x0), FLOAT(183.3189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-5.529998779296875), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.4949951171875), UNDEF(0x0), FLOAT(279.888916015625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-13.410999298095703), UNDEF(0x0), FLOAT(1.3189997673034668), UNDEF(0x0), FLOAT(20.865997314453125), UNDEF(0x0), FLOAT(54.49198913574219), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-14.90999984741211), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.197998046875), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-12.109996795654297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(20.485000610351562), UNDEF(0x0), FLOAT(296.1669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), FLOAT(-16.313995361328125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.048995971679688), UNDEF(0x0), FLOAT(351.0089111328125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), FLOAT(-8.08599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(27.071998596191406), UNDEF(0x0), FLOAT(171.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), FLOAT(-10.683998107910156), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.727996826171875), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#G[5]#L_0#M[V]#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat20', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[0]#L[6]#M[3]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#G[2]#L_7#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L_0#M[V]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[3]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chr0310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04a', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04aLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chrx000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'chr0510a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'chr5513b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-8.316997528076172), UNDEF(0x0), FLOAT(1.0289998054504395), UNDEF(0x0), FLOAT(18.222000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-8.16299819946289), UNDEF(0x0), FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(26.51599884033203), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-8.4219970703125), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(25.906997680664062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-8.060997009277344), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(18.093994140625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-8.09499740600586), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.891998291015625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.614997863769531), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(24.992996215820312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-14.669998168945312), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.399993896484375), UNDEF(0x0), FLOAT(263.6019287109375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.615997314453125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.534996032714844), UNDEF(0x0), FLOAT(260.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.685997009277344), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.729995727539062), UNDEF(0x0), FLOAT(263.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.557998657226562), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(25.888999938964844), UNDEF(0x0), FLOAT(183.3189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-5.529998779296875), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.4949951171875), UNDEF(0x0), FLOAT(279.888916015625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-13.410999298095703), UNDEF(0x0), FLOAT(1.3189997673034668), UNDEF(0x0), FLOAT(20.865997314453125), UNDEF(0x0), FLOAT(54.49198913574219), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-14.90999984741211), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.197998046875), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-12.109996795654297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(20.485000610351562), UNDEF(0x0), FLOAT(296.1669921875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), FLOAT(-16.313995361328125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.048995971679688), UNDEF(0x0), FLOAT(351.0089111328125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), FLOAT(-8.08599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(27.071998596191406), UNDEF(0x0), FLOAT(171.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), FLOAT(-10.683998107910156), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.727996826171875), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut11

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(11))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("MomaltSetting", [])
    CallFunction("chr_create", [INT(3), 'chr0002', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachE09eat10'])
    CallFunction("PlayFrame", [INT(3), 'chr0002_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(3), '#G[0]#L_0#M_0#B_7'])
    CallFunction("chr_create", [INT(2), 'chr5003', '', or1(INT(16), INT(4))])
    CallFunction("PlayFrame", [INT(2), 'chr5003_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(2), '#G[5]#L_0#M[V]#B_7'])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachE09eat20'])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachG03kag17LeftHand'])
    CallFunction("PlayFrame", [INT(6), 'chr5005_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(4), 'chr0004', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(4), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("PlayFrame", [INT(4), 'chr0004_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(4), '#G[0]#L[6]#M[3]#B_0'])
    CallFunction("chr_create", [INT(64), 'rob0000', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(64), INT(2), 'AniEvWait', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_set_color", [INT(64), FLOAT(1.25), FLOAT(1.25), FLOAT(1.25), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(10), 'chr5007', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(10), 'chr5007_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(10), '#G[2]#L_7#M[5]#B_0'])
    CallFunction("chr_create", [INT(116), 'chr5311', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(116), 'chrx001_m_ev91000_2', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(116), '#G[0]#L_0#M[V]#B_3'])
    CallFunction("chr_create", [INT(114), 'chr5310', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(114), INT(2), 'AniAttachG03kag17', INT(-1), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("PlayFrame", [INT(114), 'chrx001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(114), '#G[0]#L_0#M[3]#B_3'])
    CallFunction("chr_create", [INT(115), 'chr0310', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(115), INT(2), 'AniAttachE01eat04a'])
    Command("SetAnimation", [INT(115), INT(2), 'AniAttachE01eat04aLeftHand'])
    CallFunction("PlayFrame", [INT(115), 'chrx000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(11077), 'chr0510a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11077), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11077), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11077), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(11078), 'chr5513b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11078), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11078), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11078), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15002), 'chr5500b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15002), 'AniMobSitKuzusi'])
    Command("SetAnimation", [INT(15002), INT(2), 'AniMobSitKuzusi', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(59904), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59905), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59909), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59910), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59911), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59912), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59906), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59907), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59908), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-8.316997528076172), FLOAT(1.0289998054504395), FLOAT(18.222000122070312), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-8.16299819946289), FLOAT(1.0130000114440918), FLOAT(26.51599884033203), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-8.4219970703125), FLOAT(1.0329999923706055), FLOAT(25.906997680664062), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59907), FLOAT(-8.060997009277344), FLOAT(1.0399999618530273), FLOAT(18.093994140625), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59908), FLOAT(-8.37099838256836), FLOAT(1.0319995880126953), FLOAT(18.871994018554688), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59909), FLOAT(-8.09499740600586), FLOAT(1.0069999694824219), FLOAT(25.891998291015625), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59910), FLOAT(-9.569999694824219), FLOAT(1.0239996910095215), FLOAT(23.74799346923828), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59911), FLOAT(-12.17599868774414), FLOAT(1.0069999694824219), FLOAT(25.099998474121094), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59912), FLOAT(-11.614997863769531), FLOAT(1.0239996910095215), FLOAT(24.992996215820312), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-14.669998168945312), FLOAT(0.25), FLOAT(23.399993896484375), FLOAT(263.6019287109375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-14.615997314453125), FLOAT(0.25), FLOAT(24.534996032714844), FLOAT(260.5009765625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.685997009277344), FLOAT(0.25), FLOAT(22.729995727539062), FLOAT(263.0499267578125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-11.557998657226562), FLOAT(0.25), FLOAT(25.888999938964844), FLOAT(183.3189697265625)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-5.529998779296875), FLOAT(0.25), FLOAT(21.4949951171875), FLOAT(279.888916015625)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-13.410999298095703), FLOAT(1.3189997673034668), FLOAT(20.865997314453125), FLOAT(54.49198913574219)])
    CallFunction("chr_set_pos", [INT(116), FLOAT(-14.90999984741211), FLOAT(0.25), FLOAT(22.197998046875), FLOAT(300.0)])
    CallFunction("chr_set_pos", [INT(114), FLOAT(-12.109996795654297), FLOAT(0.25), FLOAT(20.485000610351562), FLOAT(296.1669921875)])
    CallFunction("chr_set_pos", [INT(115), FLOAT(-16.313995361328125), FLOAT(0.25), FLOAT(23.048995971679688), FLOAT(351.0089111328125)])
    CallFunction("chr_set_pos", [INT(11077), FLOAT(-8.08599853515625), FLOAT(0.25), FLOAT(27.071998596191406), FLOAT(171.136962890625)])
    CallFunction("chr_set_pos", [INT(11078), FLOAT(-10.683998107910156), FLOAT(0.25), FLOAT(18.727996826171875), FLOAT(211.34197998046875)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-11.786998748779297), FLOAT(0.25), FLOAT(18.09600067138672), FLOAT(87.46798706054688)])
    CallFunction("chr_reset_dynamic_bone", [INT(10), INT(1), INT(1)])
    CallFunction("map_obj_play_animeclip", ['EV_Montmart_door', 'open2', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(2)])
    CallFunction("chr_release", [INT(3)])
    CallFunction("chr_release", [INT(4)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(64)])
    CallFunction("chr_release", [INT(114)])
    CallFunction("chr_release", [INT(115)])
    CallFunction("chr_release", [INT(11077)])
    CallFunction("chr_release", [INT(11078)])
    CallFunction("chr_release", [INT(11057)])
    CallFunction("chr_release", [INT(15002)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x22884
    set_current_function("EndingCut12")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[7]#L[6]#M[X]#B_0#l[7[autoL7]]#S[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'chr5302', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), 'chr0306', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L_0#M[V]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[3]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chr0310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04a', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04aLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chrx000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'chr0510a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'chr5513b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-8.316997528076172), UNDEF(0x0), FLOAT(1.0289998054504395), UNDEF(0x0), FLOAT(18.222000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-8.16299819946289), UNDEF(0x0), FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(26.51599884033203), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-8.4219970703125), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(25.906997680664062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-11.59000015258789), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(25.52599334716797), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-8.09499740600586), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.891998291015625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.614997863769531), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(24.992996215820312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-13.70199966430664), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.11699676513672), UNDEF(0x0), FLOAT(83.43798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.615997314453125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.534996032714844), UNDEF(0x0), FLOAT(260.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.685997009277344), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.729995727539062), UNDEF(0x0), FLOAT(263.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.557998657226562), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(25.888999938964844), UNDEF(0x0), FLOAT(183.3189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-8.583999633789062), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.727996826171875), UNDEF(0x0), FLOAT(163.2509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-6.798999786376953), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.771995544433594), UNDEF(0x0), FLOAT(274.7340087890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-5.8079986572265625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(20.714996337890625), UNDEF(0x0), FLOAT(281.114013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-5.059999465942383), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.919998168945312), UNDEF(0x0), FLOAT(244.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-13.410999298095703), UNDEF(0x0), FLOAT(1.4509997367858887), UNDEF(0x0), FLOAT(20.865997314453125), UNDEF(0x0), FLOAT(78.73199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-13.876998901367188), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.287994384765625), UNDEF(0x0), FLOAT(109.00900268554688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-12.109996795654297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.86499786376953), UNDEF(0x0), FLOAT(9.643997192382812), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), FLOAT(-16.313995361328125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.048995971679688), UNDEF(0x0), FLOAT(86.79498291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), FLOAT(-8.08599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(27.071998596191406), UNDEF(0x0), FLOAT(171.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), FLOAT(-10.683998107910156), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.727996826171875), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17LeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#G[7]#L[6]#M[X]#B_0#l[7[autoL7]]#S[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'chr5302', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), 'chr0306', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait2Loop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L_0#M[V]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chr5310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(114), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), 'chrx001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), '#G[0]#L_0#M[3]#B_3', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chr0310', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04a', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(115), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04aLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), 'chrx000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'chr0510a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11077), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'chr5513b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachCup', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11078), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-8.316997528076172), UNDEF(0x0), FLOAT(1.0289998054504395), UNDEF(0x0), FLOAT(18.222000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-8.16299819946289), UNDEF(0x0), FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(26.51599884033203), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-8.4219970703125), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(25.906997680664062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-11.59000015258789), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(25.52599334716797), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-8.09499740600586), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.891998291015625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.614997863769531), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(24.992996215820312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-13.70199966430664), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.11699676513672), UNDEF(0x0), FLOAT(83.43798828125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.615997314453125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.534996032714844), UNDEF(0x0), FLOAT(260.5009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-14.685997009277344), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.729995727539062), UNDEF(0x0), FLOAT(263.0499267578125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-11.557998657226562), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(25.888999938964844), UNDEF(0x0), FLOAT(183.3189697265625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-8.583999633789062), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.727996826171875), UNDEF(0x0), FLOAT(163.2509765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-6.798999786376953), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.771995544433594), UNDEF(0x0), FLOAT(274.7340087890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-5.8079986572265625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(20.714996337890625), UNDEF(0x0), FLOAT(281.114013671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-5.059999465942383), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.919998168945312), UNDEF(0x0), FLOAT(244.156005859375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-13.410999298095703), UNDEF(0x0), FLOAT(1.4509997367858887), UNDEF(0x0), FLOAT(20.865997314453125), UNDEF(0x0), FLOAT(78.73199462890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-13.876998901367188), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.287994384765625), UNDEF(0x0), FLOAT(109.00900268554688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0), FLOAT(-12.109996795654297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.86499786376953), UNDEF(0x0), FLOAT(9.643997192382812), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0), FLOAT(-16.313995361328125), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.048995971679688), UNDEF(0x0), FLOAT(86.79498291015625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0), FLOAT(-8.08599853515625), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(27.071998596191406), UNDEF(0x0), FLOAT(171.136962890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0), FLOAT(-10.683998107910156), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.727996826171875), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(114), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(115), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11077), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11078), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut12

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(12))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("MomaltSetting", [])
    CallFunction("chr_create", [INT(3), 'chr0002', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(3), INT(2), 'AniAttachE09eat10'])
    CallFunction("PlayFrame", [INT(3), 'chr0002_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(3), '#G[0]#L_0#M_0#B_7'])
    CallFunction("chr_create", [INT(2), 'chr5003', '', or1(INT(16), INT(4))])
    CallFunction("PlayFrame", [INT(2), 'chr5003_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachG03kag17LeftHand'])
    CallFunction("PlayFrame", [INT(6), 'chr5005_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(4), 'chr0004', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(4), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("PlayFrame", [INT(4), 'chr0004_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(4), '#G[7]#L[6]#M[X]#B_0#l[7[autoL7]]#S[1]'])
    CallFunction("chr_create", [INT(64), 'rob0000', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(64), INT(2), 'AniEvWait', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_set_color", [INT(64), FLOAT(1.25), FLOAT(1.25), FLOAT(1.25), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(10), 'chr5007', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvWait', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(5), 'chr0006', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(5), 'chr0006_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(151), 'chr5302', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(151), INT(2), 'AniEvWait2Loop', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_create", [INT(152), 'chr0306', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(152), INT(2), 'AniEvWait2Loop', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_create", [INT(116), 'chr5311', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(116), 'chrx001_m_ev91000_2', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(116), '#G[0]#L_0#M[V]#B_3'])
    CallFunction("chr_create", [INT(114), 'chr5310', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(114), INT(2), 'AniAttachG03kag17', INT(-1), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("PlayFrame", [INT(114), 'chrx001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(114), '#G[0]#L_0#M[3]#B_3'])
    CallFunction("chr_create", [INT(115), 'chr0310', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(115), INT(2), 'AniAttachE01eat04a'])
    Command("SetAnimation", [INT(115), INT(2), 'AniAttachE01eat04aLeftHand'])
    CallFunction("PlayFrame", [INT(115), 'chrx000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(11077), 'chr0510a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11077), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11077), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11077), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(11078), 'chr5513b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11078), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11078), INT(2), 'AniAttachCup', INT(-1), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [INT(11078), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15002), 'chr5500b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15002), 'AniMobSitKuzusi'])
    Command("SetAnimation", [INT(15002), INT(2), 'AniMobSitKuzusi', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(59904), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59905), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59909), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59910), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59911), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59912), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59906), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59907), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59908), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-8.316997528076172), FLOAT(1.0289998054504395), FLOAT(18.222000122070312), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-8.16299819946289), FLOAT(1.0130000114440918), FLOAT(26.51599884033203), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-8.4219970703125), FLOAT(1.0329999923706055), FLOAT(25.906997680664062), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59907), FLOAT(-11.59000015258789), FLOAT(1.0399999618530273), FLOAT(25.52599334716797), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59908), FLOAT(-8.37099838256836), FLOAT(1.0319995880126953), FLOAT(18.871994018554688), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59909), FLOAT(-8.09499740600586), FLOAT(1.0069999694824219), FLOAT(25.891998291015625), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59910), FLOAT(-9.569999694824219), FLOAT(1.0239996910095215), FLOAT(23.74799346923828), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59911), FLOAT(-12.17599868774414), FLOAT(1.0069999694824219), FLOAT(25.099998474121094), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59912), FLOAT(-11.614997863769531), FLOAT(1.0239996910095215), FLOAT(24.992996215820312), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-13.70199966430664), FLOAT(0.25), FLOAT(23.11699676513672), FLOAT(83.43798828125)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-14.615997314453125), FLOAT(0.25), FLOAT(24.534996032714844), FLOAT(260.5009765625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-14.685997009277344), FLOAT(0.25), FLOAT(22.729995727539062), FLOAT(263.0499267578125)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-11.557998657226562), FLOAT(0.25), FLOAT(25.888999938964844), FLOAT(183.3189697265625)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-8.583999633789062), FLOAT(0.25), FLOAT(23.727996826171875), FLOAT(163.2509765625)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-6.798999786376953), FLOAT(0.25), FLOAT(21.771995544433594), FLOAT(274.7340087890625)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-5.8079986572265625), FLOAT(0.25), FLOAT(20.714996337890625), FLOAT(281.114013671875)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-5.059999465942383), FLOAT(0.25), FLOAT(21.919998168945312), FLOAT(244.156005859375)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-13.410999298095703), FLOAT(1.4509997367858887), FLOAT(20.865997314453125), FLOAT(78.73199462890625)])
    CallFunction("chr_set_pos", [INT(116), FLOAT(-13.876998901367188), FLOAT(0.25), FLOAT(22.287994384765625), FLOAT(109.00900268554688)])
    CallFunction("chr_set_pos", [INT(114), FLOAT(-12.109996795654297), FLOAT(0.25), FLOAT(21.86499786376953), FLOAT(9.643997192382812)])
    CallFunction("chr_set_pos", [INT(115), FLOAT(-16.313995361328125), FLOAT(0.25), FLOAT(23.048995971679688), FLOAT(86.79498291015625)])
    CallFunction("chr_set_pos", [INT(11077), FLOAT(-8.08599853515625), FLOAT(0.25), FLOAT(27.071998596191406), FLOAT(171.136962890625)])
    CallFunction("chr_set_pos", [INT(11078), FLOAT(-10.683998107910156), FLOAT(0.25), FLOAT(18.727996826171875), FLOAT(211.34197998046875)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-11.786998748779297), FLOAT(0.25), FLOAT(18.09600067138672), FLOAT(87.46798706054688)])
    CallFunction("map_obj_play_animeclip", ['EV_Montmart_door', 'open2', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(2)])
    CallFunction("chr_release", [INT(3)])
    CallFunction("chr_release", [INT(4)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(5)])
    CallFunction("chr_release", [INT(151)])
    CallFunction("chr_release", [INT(152)])
    CallFunction("chr_release", [INT(64)])
    CallFunction("chr_release", [INT(114)])
    CallFunction("chr_release", [INT(115)])
    CallFunction("chr_release", [INT(11077)])
    CallFunction("chr_release", [INT(11078)])
    CallFunction("chr_release", [INT(11057)])
    CallFunction("chr_release", [INT(15002)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x237d5
    set_current_function("EndingCut13")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'AniEvDeskPenMove', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachPen', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskPenMove', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'AniEvDeskKatateL', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskKatateL', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'chr5302', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'AniSitWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04aLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'chr5302_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), 'chr0306', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), 'chr0306_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L_0#M_0#B_5', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'AniEvRyoteAwaseLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAwaseLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0), 'chr5513', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0), 'AniEvUdegumiFSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15030), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), 'a00kmo97', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59914), UNDEF(0x0), 'c00isu00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-8.316997528076172), UNDEF(0x0), FLOAT(1.0289998054504395), UNDEF(0x0), FLOAT(18.222000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-8.16299819946289), UNDEF(0x0), FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(26.51599884033203), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-8.4219970703125), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(25.906997680664062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-11.59000015258789), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(25.52599334716797), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-8.09499740600586), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.891998291015625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.614997863769531), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(24.992996215820312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), FLOAT(-10.319000244140625), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.352996826171875), UNDEF(0x0), FLOAT(68.42599487304688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59914), UNDEF(0x0), FLOAT(-9.48299789428711), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.194000244140625), UNDEF(0x0), FLOAT(292.2650146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-11.055000305175781), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.97899627685547), UNDEF(0x0), FLOAT(280.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-12.574996948242188), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.6719970703125), UNDEF(0x0), FLOAT(65.11398315429688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-8.618000030517578), UNDEF(0x0), FLOAT(1.0739998817443848), UNDEF(0x0), FLOAT(23.3699951171875), UNDEF(0x0), FLOAT(272.2080078125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-17.099998474121094), UNDEF(0x0), FLOAT(0.559999942779541), UNDEF(0x0), FLOAT(25.139999389648438), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.717998504638672), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.589996337890625), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-14.674999237060547), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.679000854492188), UNDEF(0x0), FLOAT(274.7340087890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-14.614997863769531), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.71099853515625), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-14.676998138427734), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.54399871826172), UNDEF(0x0), FLOAT(267.47900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.655998229980469), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.182998657226562), UNDEF(0x0), FLOAT(59.83599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-9.48299789428711), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.194000244140625), UNDEF(0x0), FLOAT(292.2650146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-9.265998840332031), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.295997619628906), UNDEF(0x0), FLOAT(277.385009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-7.452999114990234), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.50499725341797), UNDEF(0x0), FLOAT(268.822998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-7.132999420166016), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.222999572753906), UNDEF(0x0), FLOAT(283.10693359375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0), FLOAT(-10.656997680664062), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.79399871826172), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 21,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#G[0]#L_0#M_0#B_7', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'AniEvDeskPenMove', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachPen', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskPenMove', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachG03kag17', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), 'rob0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(64), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999999747378752e-06), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), FLOAT(1.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'chr5007', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'AniEvDeskKatateL', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvDeskKatateL', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'chr5302', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'AniSitWait', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(151), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE01eat04aLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), 'chr5302_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), 'chr0306', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(152), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat10', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), 'chr0306_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chr5311', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), 'chrx001_m_ev91000_2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), '#G[0]#L_0#M_0#B_5', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'AniEvRyoteAwaseLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAwaseLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvWalk', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0), 'chr5513', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0), 'AniEvUdegumiFSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15030), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'chr5500b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(15002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniMobSitKuzusi', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e01eat04a', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e01eat04b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat20', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), 'a00kmo97', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59914), UNDEF(0x0), 'c00isu00', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-8.316997528076172), UNDEF(0x0), FLOAT(1.0289998054504395), UNDEF(0x0), FLOAT(18.222000122070312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-8.16299819946289), UNDEF(0x0), FLOAT(1.0130000114440918), UNDEF(0x0), FLOAT(26.51599884033203), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-8.4219970703125), UNDEF(0x0), FLOAT(1.0329999923706055), UNDEF(0x0), FLOAT(25.906997680664062), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-11.59000015258789), UNDEF(0x0), FLOAT(1.0399999618530273), UNDEF(0x0), FLOAT(25.52599334716797), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-8.37099838256836), UNDEF(0x0), FLOAT(1.0319995880126953), UNDEF(0x0), FLOAT(18.871994018554688), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-8.09499740600586), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.891998291015625), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-9.569999694824219), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.74799346923828), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-12.17599868774414), UNDEF(0x0), FLOAT(1.0069999694824219), UNDEF(0x0), FLOAT(25.099998474121094), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-11.614997863769531), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(24.992996215820312), UNDEF(0x0), FLOAT(144.8399658203125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), FLOAT(-10.319000244140625), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), FLOAT(23.352996826171875), UNDEF(0x0), FLOAT(68.42599487304688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59914), UNDEF(0x0), FLOAT(-9.48299789428711), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.194000244140625), UNDEF(0x0), FLOAT(292.2650146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), FLOAT(-11.055000305175781), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.97899627685547), UNDEF(0x0), FLOAT(280.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), FLOAT(-12.574996948242188), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.6719970703125), UNDEF(0x0), FLOAT(65.11398315429688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0), FLOAT(-8.618000030517578), UNDEF(0x0), FLOAT(1.0739998817443848), UNDEF(0x0), FLOAT(23.3699951171875), UNDEF(0x0), FLOAT(272.2080078125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(116), UNDEF(0x0), FLOAT(-17.099998474121094), UNDEF(0x0), FLOAT(0.559999942779541), UNDEF(0x0), FLOAT(25.139999389648438), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-14.717998504638672), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.589996337890625), UNDEF(0x0), FLOAT(300.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(-14.674999237060547), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.679000854492188), UNDEF(0x0), FLOAT(274.7340087890625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-14.614997863769531), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.71099853515625), UNDEF(0x0), INT(40), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-14.676998138427734), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(24.54399871826172), UNDEF(0x0), FLOAT(267.47900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-10.655998229980469), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.182998657226562), UNDEF(0x0), FLOAT(59.83599853515625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-9.48299789428711), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(23.194000244140625), UNDEF(0x0), FLOAT(292.2650146484375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-9.265998840332031), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.295997619628906), UNDEF(0x0), FLOAT(277.385009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-7.452999114990234), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(22.50499725341797), UNDEF(0x0), FLOAT(268.822998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-7.132999420166016), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(21.222999572753906), UNDEF(0x0), FLOAT(283.10693359375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0), FLOAT(-11.786998748779297), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.09600067138672), UNDEF(0x0), FLOAT(87.46798706054688), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0), FLOAT(-10.656997680664062), UNDEF(0x0), FLOAT(0.25), UNDEF(0x0), FLOAT(18.79399871826172), UNDEF(0x0), FLOAT(211.34197998046875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Montmart_door', UNDEF(0x0), 'open2', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11053), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11057), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15002), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(15030), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut13

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(13))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("MomaltSetting", [])
    CallFunction("chr_create", [INT(3), 'chr0002', '', or1(INT(16), INT(4))])
    CallFunction("PlayFrame", [INT(3), 'chr0002_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(3), '#G[0]#L_0#M_0#B_7'])
    CallFunction("chr_create", [INT(2), 'chr5003', '', or1(INT(16), INT(4))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(2), 'AniEvDeskPenMove'])
    Command("SetAnimation", [INT(2), INT(2), 'AniAttachPen'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvDeskPenMove', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(6), INT(2), 'AniAttachG03kag17'])
    CallFunction("PlayFrame", [INT(6), 'chr5005_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(4), 'chr0004', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(4), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("PlayFrame", [INT(4), 'chr0004_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(64), 'rob0000', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(64), INT(2), 'AniEvWait', INT(0), FLOAT(9.999999747378752e-06), INT(0)])
    CallFunction("chr_set_color", [INT(64), FLOAT(1.25), FLOAT(1.25), FLOAT(1.25), INT(0), INT(0), INT(0)])
    CallFunction("chr_create", [INT(10), 'chr5007', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(10), 'AniEvDeskKatateL'])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvDeskKatateL', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(5), 'chr0006', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(5), 'chr0006_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(151), 'chr5302', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(151), 'AniSitWait'])
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachE09eat10'])
    Command("SetAnimation", [INT(151), INT(2), 'AniAttachE01eat04aLeftHand'])
    CallFunction("PlayFrame", [INT(151), 'chr5302_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(152), 'chr0306', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(152), INT(2), 'AniAttachE09eat10'])
    CallFunction("PlayFrame", [INT(152), 'chr0306_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(116), 'chr5311', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(116), 'chrx001_m_ev91000_2', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(116), '#G[0]#L_0#M_0#B_5'])
    CallFunction("chr_create", [INT(0), 'chr0000', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(0), 'chr0000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(1), 'AniEvRyoteAwaseLoop'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvRyoteAwaseLoop', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(19), 'chr5114_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvWalk', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15030), 'chr5513', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15030), 'AniEvUdegumiFSitLoop'])
    Command("SetAnimation", [INT(15030), INT(2), 'AniEvUdegumiFSitLoop', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(15002), 'chr5500b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(15002), 'AniMobSitKuzusi'])
    Command("SetAnimation", [INT(15002), INT(2), 'AniMobSitKuzusi', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(59904), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59905), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59909), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59910), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59911), 'e01eat04a', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59912), 'e01eat04b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59906), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59907), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59908), 'e09eat20', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59913), 'a00kmo97', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_color", [INT(59913), FLOAT(1.5), FLOAT(1.5), FLOAT(1.5), INT(0), INT(3), INT(0)])
    CallFunction("chr_create", [INT(59914), 'c00isu00', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-8.316997528076172), FLOAT(1.0289998054504395), FLOAT(18.222000122070312), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-8.16299819946289), FLOAT(1.0130000114440918), FLOAT(26.51599884033203), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-8.4219970703125), FLOAT(1.0329999923706055), FLOAT(25.906997680664062), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59907), FLOAT(-11.59000015258789), FLOAT(1.0399999618530273), FLOAT(25.52599334716797), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59908), FLOAT(-8.37099838256836), FLOAT(1.0319995880126953), FLOAT(18.871994018554688), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59909), FLOAT(-8.09499740600586), FLOAT(1.0069999694824219), FLOAT(25.891998291015625), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59910), FLOAT(-9.569999694824219), FLOAT(1.0239996910095215), FLOAT(23.74799346923828), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59911), FLOAT(-12.17599868774414), FLOAT(1.0069999694824219), FLOAT(25.099998474121094), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59912), FLOAT(-11.614997863769531), FLOAT(1.0239996910095215), FLOAT(24.992996215820312), FLOAT(144.8399658203125)])
    CallFunction("chr_set_pos", [INT(59913), FLOAT(-10.319000244140625), FLOAT(1.0239996910095215), FLOAT(23.352996826171875), FLOAT(68.42599487304688)])
    CallFunction("chr_set_pos", [INT(59914), FLOAT(-9.48299789428711), FLOAT(0.25), FLOAT(23.194000244140625), FLOAT(292.2650146484375)])
    CallFunction("chr_set_pos", [INT(151), FLOAT(-11.055000305175781), FLOAT(0.25), FLOAT(24.97899627685547), FLOAT(280.0)])
    CallFunction("chr_set_pos", [INT(152), FLOAT(-12.574996948242188), FLOAT(0.25), FLOAT(24.6719970703125), FLOAT(65.11398315429688)])
    CallFunction("chr_set_pos", [INT(64), FLOAT(-8.618000030517578), FLOAT(1.0739998817443848), FLOAT(23.3699951171875), FLOAT(272.2080078125)])
    CallFunction("chr_set_pos", [INT(116), FLOAT(-17.099998474121094), FLOAT(0.559999942779541), FLOAT(25.139999389648438), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-14.717998504638672), FLOAT(0.25), FLOAT(23.589996337890625), FLOAT(300.0)])
    CallFunction("chr_set_pos", [INT(5), FLOAT(-14.674999237060547), FLOAT(0.25), FLOAT(22.679000854492188), FLOAT(274.7340087890625)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-14.614997863769531), FLOAT(0.25), FLOAT(21.71099853515625), INT(40)])
    CallFunction("chr_set_pos", [INT(10), FLOAT(-14.676998138427734), FLOAT(0.25), FLOAT(24.54399871826172), FLOAT(267.47900390625)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-10.655998229980469), FLOAT(0.25), FLOAT(23.182998657226562), FLOAT(59.83599853515625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-9.48299789428711), FLOAT(0.25), FLOAT(23.194000244140625), FLOAT(292.2650146484375)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-9.265998840332031), FLOAT(0.25), FLOAT(22.295997619628906), FLOAT(277.385009765625)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-7.452999114990234), FLOAT(0.25), FLOAT(22.50499725341797), FLOAT(268.822998046875)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-7.132999420166016), FLOAT(0.25), FLOAT(21.222999572753906), FLOAT(283.10693359375)])
    CallFunction("chr_set_pos", [INT(15002), FLOAT(-11.786998748779297), FLOAT(0.25), FLOAT(18.09600067138672), FLOAT(87.46798706054688)])
    CallFunction("chr_set_pos", [INT(15030), FLOAT(-10.656997680664062), FLOAT(0.25), FLOAT(18.79399871826172), FLOAT(211.34197998046875)])
    CallFunction("chr_look_chr", [INT(10), INT(5), INT(0)])
    CallFunction("chr_look_chr", [INT(6), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Montmart_door', 'open2', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(2)])
    CallFunction("chr_release", [INT(3)])
    CallFunction("chr_release", [INT(4)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("chr_release", [INT(64)])
    CallFunction("chr_release", [INT(5)])
    CallFunction("chr_release", [INT(151)])
    CallFunction("chr_release", [INT(152)])
    CallFunction("chr_release", [INT(11053)])
    CallFunction("chr_release", [INT(11057)])
    CallFunction("chr_release", [INT(15002)])
    CallFunction("chr_release", [INT(15030)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x247f0
    set_current_function("EndingCut14")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[0]#g[0]#L[1]#l[1]#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'AniEvInoriSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvInoriSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'AniEvCraft02_03', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0264_craft', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0263_craftLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft02_03', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'c00evt03b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 's00cra01b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.115997314453125), UNDEF(0x0), FLOAT(4.784999847412109), UNDEF(0x0), FLOAT(18.94300079345703), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.785999298095703), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-21.41899871826172), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.90899658203125), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.11199951171875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.007999420166016), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-23.125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.875999450683594), UNDEF(0x0), FLOAT(90.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-22.800994873046875), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-21.755996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.30500030517578), UNDEF(0x0), FLOAT(6.802999496459961), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(-20.611000061035156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.031997680664062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.641998291015625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.858993530273438), UNDEF(0x0), FLOAT(268.31591796875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[0]#g[0]#L[1]#l[1]#M[5]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'AniEvInoriSitLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvInoriSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'AniEvCraft02_03', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0264_craft', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0263_craftLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvCraft02_03', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'c00evt03b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 's00cra01b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.115997314453125), UNDEF(0x0), FLOAT(4.784999847412109), UNDEF(0x0), FLOAT(18.94300079345703), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.785999298095703), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-21.41899871826172), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.90899658203125), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.11199951171875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.007999420166016), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-23.125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.875999450683594), UNDEF(0x0), FLOAT(90.70700073242188), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-22.800994873046875), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-21.755996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.30500030517578), UNDEF(0x0), FLOAT(6.802999496459961), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(-20.611000061035156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.031997680664062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.641998291015625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.858993530273438), UNDEF(0x0), FLOAT(268.31591796875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut14

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(14))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingEvening", [])
    CallFunction("chr_create", [INT(0), 'chr0000', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(0), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("PlayFrame", [INT(0), 'chr0000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(0), '#G[0]#g[0]#L[1]#l[1]#M[5]#B_0'])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(1), 'AniEvInoriSitLoop'])
    Command("SetAnimation", [INT(1), INT(2), 'AniEvInoriSitLoop', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_face", [INT(1), '#G[1]#g[1]#L[0]#l[0]#M[2]#B_0'])
    CallFunction("chr_create", [INT(19), 'chr5114_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(19), 'AniEvCraft02_03'])
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachEqu0264_craft'])
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachEqu0263_craftLeftHand'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEvCraft02_03', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(19), INT(32), INT(0)])
    CallFunction("chr_create", [INT(9), 'chr0112', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(9), 'chr0112_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(11), 'chr5110_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11), INT(2), 'DynamicJointOffLow'])
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachE09eat23'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(65), 'rob0001', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(65), 'rob0001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(59901), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59902), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59903), 'e09eat24', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59904), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59905), 'c00evt03b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_color", [INT(59905), multiply(FLOAT(0.2999999523162842), FLOAT(1.3999996185302734)), multiply(FLOAT(0.32499992847442627), FLOAT(1.3999996185302734)), multiply(FLOAT(0.3999999761581421), FLOAT(1.3999996185302734)), INT(0), INT(3), INT(0)])
    CallFunction("chr_create", [INT(59906), 's00cra01b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create_joint_controller", [INT(59906), 'world'])
    CallFunction("chr_set_joint_scl", [INT(59906), 'world', FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), INT(0), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-22.115997314453125), FLOAT(4.784999847412109), FLOAT(18.94300079345703), FLOAT(73.3759765625)])
    CallFunction("chr_set_pos", [INT(59902), FLOAT(-21.45599365234375), FLOAT(4.785999298095703), FLOAT(18.11499786376953), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-21.41899871826172), FLOAT(4.779998779296875), FLOAT(18.90899658203125), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-22.11199951171875), FLOAT(4.781999588012695), FLOAT(18.11499786376953), FLOAT(80.62100219726562)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-21.740997314453125), FLOAT(4.271999359130859), FLOAT(18.458999633789062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-21.740997314453125), FLOAT(4.007999420166016), FLOAT(18.458999633789062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-23.125), FLOAT(4.271999359130859), FLOAT(18.875999450683594), FLOAT(90.70700073242188)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-22.800994873046875), FLOAT(4.271999359130859), FLOAT(18.100997924804688), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-21.755996704101562), FLOAT(4.271999359130859), FLOAT(17.30500030517578), FLOAT(6.802999496459961)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(-20.611000061035156), FLOAT(4.271999359130859), FLOAT(18.031997680664062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-20.641998291015625), FLOAT(4.271999359130859), FLOAT(18.858993530273438), FLOAT(268.31591796875)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-18.06999969482422), FLOAT(4.271999359130859), FLOAT(17.7449951171875), FLOAT(270.1619873046875)])
    CallFunction("chr_look_chr", [INT(11), INT(19), INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(19), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'wait', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(19)])
    CallFunction("chr_release", [INT(9)])
    CallFunction("chr_release", [INT(11)])
    CallFunction("chr_release", [INT(65)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x250d7
    set_current_function("EndingCut15")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#L[7]#M[7]#B_5#S[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[7]#g[7]#L[0]#l[0]#M[1]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0264_craft', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0263_craftLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#G[#0c7]#g[#0c7]#L[#0c0]#l[#0c0]#M[#0c1]#B[#0c0]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'c00evt03b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 's00cra01b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.115997314453125), UNDEF(0x0), FLOAT(4.784999847412109), UNDEF(0x0), FLOAT(18.94300079345703), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.785999298095703), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-21.41899871826172), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.90899658203125), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.11199951171875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.007999420166016), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.599998474121094), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(20.399993896484375), UNDEF(0x0), FLOAT(10.709999084472656), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-23.032997131347656), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-21.755996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.30500030517578), UNDEF(0x0), FLOAT(6.802999496459961), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(-20.611000061035156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.031997680664062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.641998291015625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.858993530273438), UNDEF(0x0), FLOAT(290.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16384), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#L[7]#M[7]#B_5#S[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[7]#g[7]#L[0]#l[0]#M[1]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0264_craft', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0263_craftLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#G[#0c7]#g[#0c7]#L[#0c0]#l[#0c0]#M[#0c1]#B[#0c0]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHoldCupSit', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'c00evt03b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 's00cra01b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.115997314453125), UNDEF(0x0), FLOAT(4.784999847412109), UNDEF(0x0), FLOAT(18.94300079345703), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.785999298095703), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-21.41899871826172), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.90899658203125), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.11199951171875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.007999420166016), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.599998474121094), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(20.399993896484375), UNDEF(0x0), FLOAT(10.709999084472656), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-23.032997131347656), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-21.755996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.30500030517578), UNDEF(0x0), FLOAT(6.802999496459961), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(-20.611000061035156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.031997680664062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.641998291015625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.858993530273438), UNDEF(0x0), FLOAT(290.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16384), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'wait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut15

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(15))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingEvening", [])
    CallFunction("chr_create", [INT(0), 'chr0000', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(0), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("PlayFrame", [INT(0), 'chr0000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(0), '#G[1]#L[7]#M[7]#B_5#S[1]'])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_dynamic_bone_influence", [INT(1), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("PlayFrame", [INT(1), 'chr5001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(1), '#G[7]#g[7]#L[0]#l[0]#M[1]#B_0'])
    CallFunction("chr_create", [INT(19), 'chr5114_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachEqu0264_craft'])
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachEqu0263_craftLeftHand'])
    CallFunction("PlayFrame", [INT(19), 'chr5114_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(19), '#G[#0c7]#g[#0c7]#L[#0c0]#l[#0c0]#M[#0c1]#B[#0c0]'])
    CallFunction("chr_create", [INT(9), 'chr0112', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(9), INT(2), 'DynamicJointOffLow'])
    CallFunction("PlayFrame", [INT(9), 'chr0112_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(11), 'chr5110_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(11), 'AniEvHoldCupSit'])
    Command("SetAnimation", [INT(11), INT(2), 'DynamicJointOffLow'])
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachE09eat23'])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvHoldCupSit', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_create", [INT(65), 'rob0001', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(65), 'rob0001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(59901), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59902), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59903), 'e09eat24', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59904), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59905), 'c00evt03b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_color", [INT(59905), multiply(FLOAT(0.2999999523162842), FLOAT(1.3999996185302734)), multiply(FLOAT(0.32499992847442627), FLOAT(1.3999996185302734)), multiply(FLOAT(0.3999999761581421), FLOAT(1.3999996185302734)), INT(0), INT(3), INT(0)])
    CallFunction("chr_create", [INT(59906), 's00cra01b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create_joint_controller", [INT(59906), 'world'])
    CallFunction("chr_set_joint_scl", [INT(59906), 'world', FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), INT(0), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-22.115997314453125), FLOAT(4.784999847412109), FLOAT(18.94300079345703), FLOAT(73.3759765625)])
    CallFunction("chr_set_pos", [INT(59902), FLOAT(-21.45599365234375), FLOAT(4.785999298095703), FLOAT(18.11499786376953), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-21.41899871826172), FLOAT(4.779998779296875), FLOAT(18.90899658203125), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-22.11199951171875), FLOAT(4.781999588012695), FLOAT(18.11499786376953), FLOAT(80.62100219726562)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-21.740997314453125), FLOAT(4.271999359130859), FLOAT(18.458999633789062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-21.740997314453125), FLOAT(4.007999420166016), FLOAT(18.458999633789062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-22.599998474121094), FLOAT(4.25), FLOAT(20.399993896484375), FLOAT(10.709999084472656)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-23.032997131347656), FLOAT(4.271999359130859), FLOAT(18.100997924804688), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-21.755996704101562), FLOAT(4.271999359130859), FLOAT(17.30500030517578), FLOAT(6.802999496459961)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(-20.611000061035156), FLOAT(4.271999359130859), FLOAT(18.031997680664062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-20.641998291015625), FLOAT(4.271999359130859), FLOAT(18.858993530273438), FLOAT(290.0)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-18.06999969482422), FLOAT(4.271999359130859), FLOAT(17.7449951171875), FLOAT(270.1619873046875)])
    CallFunction("chr_set_flag", [INT(11), INT(16384)])
    CallFunction("chr_look_chr", [INT(9), INT(0), INT(0)])
    CallFunction("chr_look_chr", [INT(11), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'wait', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(19)])
    CallFunction("chr_release", [INT(9)])
    CallFunction("chr_release", [INT(11)])
    CallFunction("chr_release", [INT(65)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x259ce
    set_current_function("EndingCut16")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#L[7]#M[7]#B_5#S[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[7]#L_7#M[W]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0264_craft', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0263_craftLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#G[7]#L_7#M[U]#B_4', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#G[4]#L[1]#M[Y]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'c00evt03b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 's00cra01b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.115997314453125), UNDEF(0x0), FLOAT(4.784999847412109), UNDEF(0x0), FLOAT(18.94300079345703), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.785999298095703), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-21.41899871826172), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.90899658203125), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.11199951171875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.007999420166016), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-19.099998474121094), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(14.066997528076172), UNDEF(0x0), FLOAT(118.98397827148438), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-23.032997131347656), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-21.755996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.235000610351562), UNDEF(0x0), FLOAT(329.221923828125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(-20.72699737548828), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.495994567871094), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(19.099998474121094), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16384), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 22,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#G[1]#L[7]#M[7]#B_5#S[1]', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#G[7]#L_7#M[W]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0264_craft', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachEqu0263_craftLeftHand', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), 'chr5114_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#G[7]#L_7#M[U]#B_4', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(9), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), 'chr0112_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'DynamicJointOffLow', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniAttachE09eat23', UNDEF(0x0)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'chr5110_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#G[4]#L[1]#M[Y]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), 'rob0001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'e09eat24', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'c00evt03b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), UNDEF(0x0), UNDEF(0x3), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 's00cra01b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), FLOAT(0.9499998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.115997314453125), UNDEF(0x0), FLOAT(4.784999847412109), UNDEF(0x0), FLOAT(18.94300079345703), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-21.45599365234375), UNDEF(0x0), FLOAT(4.785999298095703), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-21.41899871826172), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.90899658203125), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.11199951171875), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.11499786376953), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.740997314453125), UNDEF(0x0), FLOAT(4.007999420166016), UNDEF(0x0), FLOAT(18.458999633789062), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-19.099998474121094), UNDEF(0x0), FLOAT(4.25), UNDEF(0x0), FLOAT(14.066997528076172), UNDEF(0x0), FLOAT(118.98397827148438), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-23.032997131347656), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.100997924804688), UNDEF(0x0), FLOAT(90.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-21.755996704101562), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(16.235000610351562), UNDEF(0x0), FLOAT(329.221923828125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), FLOAT(-20.72699737548828), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(18.0), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-20.495994567871094), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(19.099998474121094), UNDEF(0x0), FLOAT(270.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0), FLOAT(-18.06999969482422), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.7449951171875), UNDEF(0x0), FLOAT(270.1619873046875), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16384), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(65), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut16

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(16))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingEvening", [])
    CallFunction("chr_create", [INT(0), 'chr0000', '', or1(INT(16), INT(4))])
    Command("SetAnimation", [INT(0), INT(2), 'DynamicJointOffLow', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("PlayFrame", [INT(0), 'chr0000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(0), '#G[1]#L[7]#M[7]#B_5#S[1]'])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("chr_set_dynamic_bone_influence", [INT(1), FLOAT(0.0), FLOAT(0.0), '', INT(0)])
    CallFunction("PlayFrame", [INT(1), 'chr5001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(1), '#G[7]#L_7#M[W]#B_0'])
    CallFunction("chr_create", [INT(19), 'chr5114_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachEqu0264_craft'])
    Command("SetAnimation", [INT(19), INT(2), 'AniAttachEqu0263_craftLeftHand'])
    CallFunction("PlayFrame", [INT(19), 'chr5114_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(19), '#G[7]#L_7#M[U]#B_4'])
    CallFunction("chr_create", [INT(9), 'chr0112', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(9), INT(2), 'DynamicJointOffLow'])
    CallFunction("PlayFrame", [INT(9), 'chr0112_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(11), 'chr5110_c10', '', or1(or1(INT(16), INT(4)), INT(8))])
    Command("SetAnimation", [INT(11), INT(2), 'DynamicJointOffLow'])
    Command("SetAnimation", [INT(11), INT(2), 'AniAttachE09eat23'])
    CallFunction("PlayFrame", [INT(11), 'chr5110_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_face", [INT(11), '#G[4]#L[1]#M[Y]#B_0'])
    CallFunction("chr_create", [INT(65), 'rob0001', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(65), 'rob0001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(59901), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59902), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59903), 'e09eat24', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59904), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59905), 'c00evt03b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_color", [INT(59905), multiply(FLOAT(0.2999999523162842), FLOAT(1.3999996185302734)), multiply(FLOAT(0.32499992847442627), FLOAT(1.3999996185302734)), multiply(FLOAT(0.3999999761581421), FLOAT(1.3999996185302734)), INT(0), INT(3), INT(0)])
    CallFunction("chr_create", [INT(59906), 's00cra01b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create_joint_controller", [INT(59906), 'world'])
    CallFunction("chr_set_joint_scl", [INT(59906), 'world', FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), FLOAT(0.9499998092651367), INT(0), FLOAT(0.0), INT(3)])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-22.115997314453125), FLOAT(4.784999847412109), FLOAT(18.94300079345703), FLOAT(73.3759765625)])
    CallFunction("chr_set_pos", [INT(59902), FLOAT(-21.45599365234375), FLOAT(4.785999298095703), FLOAT(18.11499786376953), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-21.41899871826172), FLOAT(4.779998779296875), FLOAT(18.90899658203125), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-22.11199951171875), FLOAT(4.781999588012695), FLOAT(18.11499786376953), FLOAT(80.62100219726562)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-21.740997314453125), FLOAT(4.271999359130859), FLOAT(18.458999633789062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-21.740997314453125), FLOAT(4.007999420166016), FLOAT(18.458999633789062), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-19.099998474121094), FLOAT(4.25), FLOAT(14.066997528076172), FLOAT(118.98397827148438)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-23.032997131347656), FLOAT(4.271999359130859), FLOAT(18.100997924804688), FLOAT(90.0)])
    CallFunction("chr_set_pos", [INT(19), FLOAT(-21.755996704101562), FLOAT(4.271999359130859), FLOAT(16.235000610351562), FLOAT(329.221923828125)])
    CallFunction("chr_set_pos", [INT(9), FLOAT(-20.72699737548828), FLOAT(4.271999359130859), FLOAT(18.0), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(11), FLOAT(-20.495994567871094), FLOAT(4.271999359130859), FLOAT(19.099998474121094), FLOAT(270.0)])
    CallFunction("chr_set_pos", [INT(65), FLOAT(-18.06999969482422), FLOAT(4.271999359130859), FLOAT(17.7449951171875), FLOAT(270.1619873046875)])
    CallFunction("chr_set_flag", [INT(11), INT(16384)])
    CallFunction("chr_look_chr", [INT(9), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'open1', INT(0), INT(0), INT(0)])
    CallFunction("map_obj_wait_animeclip_frame", ['EV_Office_door', INT(3), INT(0)])
    CallFunction("map_obj_set_animeclip_speed", ['EV_Office_door', INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(19)])
    CallFunction("chr_release", [INT(9)])
    CallFunction("chr_release", [INT(11)])
    CallFunction("chr_release", [INT(65)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x262dc
    set_current_function("EndingCut20")
    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'AniEvByeLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvByeLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.076995849609375), UNDEF(0x0), FLOAT(4.791999816894531), UNDEF(0x0), FLOAT(18.932998657226562), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-22.079994201660156), UNDEF(0x0), FLOAT(4.803998947143555), UNDEF(0x0), FLOAT(18.93199920654297), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.07799530029297), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.935997009277344), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.08300018310547), UNDEF(0x0), FLOAT(4.815999984741211), UNDEF(0x0), FLOAT(18.927993774414062), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-22.1199951171875), UNDEF(0x0), FLOAT(4.772998809814453), UNDEF(0x0), FLOAT(19.12299346923828), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.902000427246094), UNDEF(0x0), FLOAT(4.771999359130859), UNDEF(0x0), FLOAT(19.029998779296875), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-22.00499725341797), UNDEF(0x0), FLOAT(4.772998809814453), UNDEF(0x0), FLOAT(19.094993591308594), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-21.89599609375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.893997192382812), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-22.03699493408203), UNDEF(0x0), FLOAT(4.827999114990234), UNDEF(0x0), FLOAT(18.964996337890625), UNDEF(0x0), FLOAT(144.61798095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-22.099998474121094), UNDEF(0x0), FLOAT(4.826000213623047), UNDEF(0x0), FLOAT(18.96099853515625), UNDEF(0x0), FLOAT(17.53099822998047), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-22.065994262695312), UNDEF(0x0), FLOAT(4.8339996337890625), UNDEF(0x0), FLOAT(18.96599578857422), UNDEF(0x0), FLOAT(346.722900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-22.084999084472656), UNDEF(0x0), FLOAT(4.823999404907227), UNDEF(0x0), FLOAT(18.917999267578125), UNDEF(0x0), FLOAT(118.7969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), FLOAT(-21.97899627685547), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.628997802734375), UNDEF(0x0), FLOAT(209.5279541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.300994873046875), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.203994750976562), UNDEF(0x0), FLOAT(128.8089599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-20.399993896484375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(15.525997161865234), UNDEF(0x0), FLOAT(314.3919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-18.589996337890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(15.562999725341797), UNDEF(0x0), FLOAT(300.6859130859375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-18.308998107910156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.361000061035156), UNDEF(0x0), FLOAT(74.4010009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-19.35699462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(14.541000366210938), UNDEF(0x0), FLOAT(150.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-19.120994567871094), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(12.916999816894531), UNDEF(0x0), FLOAT(38.43998718261719), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(9017), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 24,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'chr0000_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'chr5001_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'chr5003', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'AniEvByeLoop', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvByeLoop', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(9.999997564591467e-05), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(32), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 27,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'chr0002_m_ev91000', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'chr0004', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), 'chr5005', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'g00eat17', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'world', UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), 'world', UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), 'e09eat23b', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), 'e09eat11', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), 'e00kmo02', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59901), UNDEF(0x0), FLOAT(-22.076995849609375), UNDEF(0x0), FLOAT(4.791999816894531), UNDEF(0x0), FLOAT(18.932998657226562), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59902), UNDEF(0x0), FLOAT(-22.079994201660156), UNDEF(0x0), FLOAT(4.803998947143555), UNDEF(0x0), FLOAT(18.93199920654297), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59903), UNDEF(0x0), FLOAT(-22.07799530029297), UNDEF(0x0), FLOAT(4.779998779296875), UNDEF(0x0), FLOAT(18.935997009277344), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59904), UNDEF(0x0), FLOAT(-22.08300018310547), UNDEF(0x0), FLOAT(4.815999984741211), UNDEF(0x0), FLOAT(18.927993774414062), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59905), UNDEF(0x0), FLOAT(-22.1199951171875), UNDEF(0x0), FLOAT(4.772998809814453), UNDEF(0x0), FLOAT(19.12299346923828), UNDEF(0x0), FLOAT(73.3759765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59906), UNDEF(0x0), FLOAT(-21.902000427246094), UNDEF(0x0), FLOAT(4.771999359130859), UNDEF(0x0), FLOAT(19.029998779296875), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59907), UNDEF(0x0), FLOAT(-22.00499725341797), UNDEF(0x0), FLOAT(4.772998809814453), UNDEF(0x0), FLOAT(19.094993591308594), UNDEF(0x0), FLOAT(273.6629638671875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59908), UNDEF(0x0), FLOAT(-21.89599609375), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.893997192382812), UNDEF(0x0), FLOAT(80.62100219726562), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59909), UNDEF(0x0), FLOAT(-22.03699493408203), UNDEF(0x0), FLOAT(4.827999114990234), UNDEF(0x0), FLOAT(18.964996337890625), UNDEF(0x0), FLOAT(144.61798095703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59910), UNDEF(0x0), FLOAT(-22.099998474121094), UNDEF(0x0), FLOAT(4.826000213623047), UNDEF(0x0), FLOAT(18.96099853515625), UNDEF(0x0), FLOAT(17.53099822998047), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59911), UNDEF(0x0), FLOAT(-22.065994262695312), UNDEF(0x0), FLOAT(4.8339996337890625), UNDEF(0x0), FLOAT(18.96599578857422), UNDEF(0x0), FLOAT(346.722900390625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59912), UNDEF(0x0), FLOAT(-22.084999084472656), UNDEF(0x0), FLOAT(4.823999404907227), UNDEF(0x0), FLOAT(18.917999267578125), UNDEF(0x0), FLOAT(118.7969970703125), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(59913), UNDEF(0x0), FLOAT(-21.97899627685547), UNDEF(0x0), FLOAT(4.781999588012695), UNDEF(0x0), FLOAT(18.628997802734375), UNDEF(0x0), FLOAT(209.5279541015625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-22.300994873046875), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(17.203994750976562), UNDEF(0x0), FLOAT(128.8089599609375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-20.399993896484375), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(15.525997161865234), UNDEF(0x0), FLOAT(314.3919677734375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-18.589996337890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(15.562999725341797), UNDEF(0x0), FLOAT(300.6859130859375), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-18.308998107910156), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(13.361000061035156), UNDEF(0x0), FLOAT(74.4010009765625), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-19.35699462890625), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(14.541000366210938), UNDEF(0x0), FLOAT(150.865966796875), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-19.120994567871094), UNDEF(0x0), FLOAT(4.271999359130859), UNDEF(0x0), FLOAT(12.916999816894531), UNDEF(0x0), FLOAT(38.43998718261719), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = ['EV_Office_door', UNDEF(0x0), 'open1', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 29,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EndingCut20

    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", INT(20))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("EVENT_BEGIN", [INT(9017)])
    CallFunction("fade_in", [FLOAT(0.09999999403953552), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("ui_close_cinema_frame", [])
    CallFunction("OfficeSettingNight", [])
    CallFunction("chr_create", [INT(0), 'chr0000', '', or1(INT(16), INT(4))])
    CallFunction("PlayFrame", [INT(0), 'chr0000_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(1), 'chr5001_c10', '', or1(INT(16), INT(4))])
    CallFunction("PlayFrame", [INT(1), 'chr5001_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(2), 'chr5003', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_load_animeclip_by_anifunc", [INT(2), 'AniEvByeLoop'])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvByeLoop', INT(0), FLOAT(9.999997564591467e-05), INT(0)])
    CallFunction("chr_set_animeclip_frame", [INT(2), INT(32), INT(0)])
    CallFunction("chr_create", [INT(3), 'chr0002', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("PlayFrame", [INT(3), 'chr0002_m_ev91000', LoadVar("VAR_0")])
    CallFunction("chr_create", [INT(4), 'chr0004', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(6), 'chr5005', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_color", [INT(6), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), FLOAT(0.6999998092651367), INT(0), INT(3), INT(0)])
    CallFunction("chr_create", [INT(59901), 'g00eat17', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59902), 'g00eat17', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59903), 'g00eat17', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59904), 'g00eat17', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create_joint_controller", [INT(59901), 'world'])
    CallFunction("chr_create_joint_controller", [INT(59902), 'world'])
    CallFunction("chr_create_joint_controller", [INT(59903), 'world'])
    CallFunction("chr_create_joint_controller", [INT(59904), 'world'])
    CallFunction("chr_set_joint_scl", [INT(59901), 'world', FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), INT(0), INT(0), INT(3)])
    CallFunction("chr_set_joint_scl", [INT(59902), 'world', FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), INT(0), INT(0), INT(3)])
    CallFunction("chr_set_joint_scl", [INT(59903), 'world', FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), INT(0), INT(0), INT(3)])
    CallFunction("chr_set_joint_scl", [INT(59904), 'world', FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), INT(0), INT(0), INT(3)])
    CallFunction("chr_create", [INT(59905), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59906), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59907), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59908), 'e09eat23b', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59909), 'e09eat11', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59910), 'e09eat11', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59911), 'e09eat11', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59912), 'e09eat11', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_create", [INT(59913), 'e00kmo02', '', or1(or1(INT(16), INT(4)), INT(8))])
    CallFunction("chr_set_pos", [INT(59901), FLOAT(-22.076995849609375), FLOAT(4.791999816894531), FLOAT(18.932998657226562), FLOAT(73.3759765625)])
    CallFunction("chr_set_pos", [INT(59902), FLOAT(-22.079994201660156), FLOAT(4.803998947143555), FLOAT(18.93199920654297), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59903), FLOAT(-22.07799530029297), FLOAT(4.779998779296875), FLOAT(18.935997009277344), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59904), FLOAT(-22.08300018310547), FLOAT(4.815999984741211), FLOAT(18.927993774414062), FLOAT(80.62100219726562)])
    CallFunction("chr_set_pos", [INT(59905), FLOAT(-22.1199951171875), FLOAT(4.772998809814453), FLOAT(19.12299346923828), FLOAT(73.3759765625)])
    CallFunction("chr_set_pos", [INT(59906), FLOAT(-21.902000427246094), FLOAT(4.771999359130859), FLOAT(19.029998779296875), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59907), FLOAT(-22.00499725341797), FLOAT(4.772998809814453), FLOAT(19.094993591308594), FLOAT(273.6629638671875)])
    CallFunction("chr_set_pos", [INT(59908), FLOAT(-21.89599609375), FLOAT(4.781999588012695), FLOAT(18.893997192382812), FLOAT(80.62100219726562)])
    CallFunction("chr_set_pos", [INT(59909), FLOAT(-22.03699493408203), FLOAT(4.827999114990234), FLOAT(18.964996337890625), FLOAT(144.61798095703125)])
    CallFunction("chr_set_pos", [INT(59910), FLOAT(-22.099998474121094), FLOAT(4.826000213623047), FLOAT(18.96099853515625), FLOAT(17.53099822998047)])
    CallFunction("chr_set_pos", [INT(59911), FLOAT(-22.065994262695312), FLOAT(4.8339996337890625), FLOAT(18.96599578857422), FLOAT(346.722900390625)])
    CallFunction("chr_set_pos", [INT(59912), FLOAT(-22.084999084472656), FLOAT(4.823999404907227), FLOAT(18.917999267578125), FLOAT(118.7969970703125)])
    CallFunction("chr_set_pos", [INT(59913), FLOAT(-21.97899627685547), FLOAT(4.781999588012695), FLOAT(18.628997802734375), FLOAT(209.5279541015625)])
    CallFunction("chr_set_pos", [INT(0), FLOAT(-22.300994873046875), FLOAT(4.271999359130859), FLOAT(17.203994750976562), FLOAT(128.8089599609375)])
    CallFunction("chr_set_pos", [INT(1), FLOAT(-20.399993896484375), FLOAT(4.271999359130859), FLOAT(15.525997161865234), FLOAT(314.3919677734375)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(-18.589996337890625), FLOAT(4.271999359130859), FLOAT(15.562999725341797), FLOAT(300.6859130859375)])
    CallFunction("chr_set_pos", [INT(3), FLOAT(-18.308998107910156), FLOAT(4.271999359130859), FLOAT(13.361000061035156), FLOAT(74.4010009765625)])
    CallFunction("chr_set_pos", [INT(4), FLOAT(-19.35699462890625), FLOAT(4.271999359130859), FLOAT(14.541000366210938), FLOAT(150.865966796875)])
    CallFunction("chr_set_pos", [INT(6), FLOAT(-19.120994567871094), FLOAT(4.271999359130859), FLOAT(12.916999816894531), FLOAT(38.43998718261719)])
    CallFunction("chr_look_chr", [INT(6), INT(0), INT(0)])
    CallFunction("map_obj_play_animeclip", ['EV_Office_door', 'open1', INT(0), INT(0), INT(0)])
    CallFunction("debug_wait", [])
    CallFunction("event_maya_scene_release", [INT(0)])
    CallFunction("ReleaseEffect", [])
    CallFunction("chr_release", [INT(0)])
    CallFunction("chr_release", [INT(1)])
    CallFunction("chr_release", [INT(2)])
    CallFunction("chr_release", [INT(3)])
    CallFunction("chr_release", [INT(4)])
    CallFunction("chr_release", [INT(6)])
    CallFunction("EVENT_END", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()

    compile()

script()