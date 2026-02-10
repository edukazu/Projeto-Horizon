from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "l1100",
	varin= [],
	varout= [],
    )
    add_function(
	name= "CHR_ERASE",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_NO",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_HEAD_YES",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_LOOK_RESET",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.2999999523162842)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SET_BIKE_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['AniEvRideBikeWait', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SET_CAR_RIDE",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0xa), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = ['AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CHR_SHOW",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "CROSS_FADE",
	input_args  = [UNDEF(0x9)],
	output_args = [FLOAT(0.25)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "DOF_ON",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_HIYAASE",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_MOYA_LOOP",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_PA",
	input_args  = [UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), FLOAT(1.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "EMO_STOP",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "EV_03C_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03C_01_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03C_01_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_03C_01_01_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_00_00_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_00_05",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_00_05_END",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_01_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "EV_04_01_00_END",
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
	name= "Insa_01",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Insa_03",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Insa_06",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Insa_07",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Insa_08",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Insa_08b",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Insa_10",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "Insa_11",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MAPOBJ_DISABLE",
	input_args  = [UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L1100",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L1100_2",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L1100_EV_04_00_00",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L1100_Morning",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "MoveCar_L1100_VanCar4",
	input_args  = [],
	output_args = [],
	b0= 0x0,
	b1= 0x0,
    )

    add_function(
	name= "PARTY_FACE",
	input_args  = [UNDEF(0xa)],
	output_args = ['#E_0#M_0#B_0'],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_ERASE",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_LOAD",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "PTRT_SHOW",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), FLOAT(0.0)],
	b0= 0x1,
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
	name= "SHOW_EYECATCH",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "SOUND_PLAY_BGM",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0), INT(0), INT(0), INT(244)],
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
	name= "camera_distance",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(3), INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "camera_eye",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "camera_set_calc_mode",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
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
	name= "chr_attach_chr",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_load_model",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x9)],
	output_args = [INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_obj",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_attach_play_animeclip",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(0), INT(0)],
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
	name= "chr_is_exist",
	input_args  = [UNDEF(0x1)],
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
	name= "chr_look_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_look_roll",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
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
	name= "chr_set_display_name",
	input_args  = [UNDEF(0x1), UNDEF(0x2)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_dynamic_bone_move_sensitivity",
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
	name= "chr_set_joint_rot",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_look_ik_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pointlight_enable",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0xa)],
	output_args = [''],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_pointlight_param",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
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
	name= "chr_set_shadow_offset",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_set_wind_influence",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(3)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_show_emotion",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(1.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "chr_stop_emotion",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "event_reset_allskip",
	input_args  = [],
	output_args = [],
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
	name= "fade_wait_capture",
	input_args  = [],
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
	name= "map_start_loop_move",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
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
	name= "mes_effect_close_wait",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_effect_coordinate",
	input_args  = [UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), FLOAT(2.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_set_auto",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "mes_subtitle_close_wait",
	input_args  = [UNDEF(0x9)],
	output_args = [INT(65535)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "movie_play",
	input_args  = [UNDEF(0x2), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "movie_wait",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "party_is_join",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(-1)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_create",
	input_args  = [UNDEF(0x1), UNDEF(0x2), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(-1), INT(-1), INT(-1), INT(-1), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_release",
	input_args  = [UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_alpha",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_pos",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_set_scale",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
	output_args = [FLOAT(0.0), INT(0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "portrait_show",
	input_args  = [UNDEF(0x1)],
	output_args = [],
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
	name= "screen_dof_set_focus_range",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9)],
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
	name= "sound_mute_filter",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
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
	name= "sound_set_filter",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_set_se_volume",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "sound_stop_bgm",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [INT(0)],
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
	name= "terminate",
	input_args  = [UNDEF(0x1), UNDEF(0x1)],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_close_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x9)],
	output_args = [FLOAT(0.0)],
	b0= 0x1,
	b1= 0x0,
    )

    add_function(
	name= "ui_open_phone_cutin",
	input_args  = [UNDEF(0x1), UNDEF(0x1), UNDEF(0x1), UNDEF(0x9), UNDEF(0x9), UNDEF(0x9)],
	output_args = [INT(65535), INT(65535), INT(0)],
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

#-------------------------
#original file addr: 0x185b8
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
#original file addr: 0x185ce
    set_current_function("terminate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions terminate

    Command("Cmd_system_04", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x185e9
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
#original file addr: 0x185ff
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
#original file addr: 0x18629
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
#original file addr: 0x18644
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
#original file addr: 0x1865f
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
#original file addr: 0x18684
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
#original file addr: 0x186a4
    set_current_function("chr_look_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_pos

    Command("Cmd_characters_06", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x186ce
    set_current_function("chr_look_roll")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_look_roll

    Command("Cmd_characters_07", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x186ee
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
#original file addr: 0x18709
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
#original file addr: 0x1873d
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
#original file addr: 0x18758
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
#original file addr: 0x1878c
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
#original file addr: 0x187ac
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
#original file addr: 0x187db
    set_current_function("camera_eye")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_eye

    Command("Cmd_camera_01", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1880a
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
#original file addr: 0x18839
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
#original file addr: 0x1885e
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
#original file addr: 0x18883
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
#original file addr: 0x1889e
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
#original file addr: 0x188c3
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
#original file addr: 0x188e8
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
#original file addr: 0x188fe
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
#original file addr: 0x1890b
    set_current_function("sound_set_filter")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_filter

    Command("Cmd_sound_05", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1893a
    set_current_function("sound_mute_filter")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_mute_filter

    Command("Cmd_sound_06", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1895a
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
#original file addr: 0x18993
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
#original file addr: 0x189ae
    set_current_function("sound_set_se_volume")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_set_se_volume

    Command("Cmd_sound_16", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x189ce
    set_current_function("movie_play")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(8), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions movie_play

    Command("Cmd_movies_00", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x189ee
    set_current_function("movie_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(8), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions movie_wait

    Command("Cmd_movies_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18a04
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
#original file addr: 0x18a1a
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
#original file addr: 0x18a27
    set_current_function("map_start_loop_move")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(11), UNDEF(0x0), INT(28), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions map_start_loop_move

    Command("Cmd_map_1C", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18a42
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
#original file addr: 0x18a5d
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
#original file addr: 0x18a78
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
#original file addr: 0x18a9d
    set_current_function("chr_set_pointlight_enable")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(50), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pointlight_enable

    Command("Cmd_characters_32", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18abd
    set_current_function("chr_set_pointlight_param")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(51), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_pointlight_param

    Command("Cmd_characters_33", [LoadVar("PARAM_12"), LoadVar("PARAM_11"), LoadVar("PARAM_10"), LoadVar("PARAM_9"), LoadVar("PARAM_8"), LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_13", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18b0f
    set_current_function("chr_set_look_ik_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(65), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_look_ik_influence

    Command("Cmd_characters_41", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18b2f
    set_current_function("chr_attach_load_model")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(72), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_load_model

    Command("Cmd_characters_48", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18b54
    set_current_function("chr_attach_obj")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(74), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_obj

    Command("Cmd_characters_4A", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18b79
    set_current_function("chr_attach_play_animeclip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(77), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_attach_play_animeclip

    Command("Cmd_characters_4D", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18ba8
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
#original file addr: 0x18bec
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
#original file addr: 0x18c07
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
#original file addr: 0x18c27
    set_current_function("chr_set_dynamic_bone_move_sensitivity")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(98), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_dynamic_bone_move_sensitivity

    Command("Cmd_characters_62", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18c42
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
#original file addr: 0x18c5d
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
#original file addr: 0x18c78
    set_current_function("chr_set_joint_rot")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(132), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_joint_rot

    Command("Cmd_characters_84", [LoadVar("PARAM_7"), LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_8", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18cb1
    set_current_function("chr_show_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(137), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_show_emotion

    Command("Cmd_characters_89", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18ce5
    set_current_function("chr_stop_emotion")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(139), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_stop_emotion

    Command("Cmd_characters_8B", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18cfb
    set_current_function("EMO_PA")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_PA

    CallFunction("chr_show_emotion", [INT(22), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18d3a
    set_current_function("EMO_HIYAASE")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_HIYAASE

    CallFunction("chr_show_emotion", [INT(23), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18d79
    set_current_function("EMO_MOYA_LOOP")
    add_struct(
	id = 88,
	nb_sth1 = 0x0,
	array2 = [INT(33), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0)],
    )

#Instructions EMO_MOYA_LOOP

    CallFunction("chr_show_emotion", [INT(33), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(1)])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18db8
    set_current_function("EMO_STOP")
    add_struct(
	id = 89,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions EMO_STOP

    CallFunction("chr_stop_emotion", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18dd7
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
#original file addr: 0x18e06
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
#original file addr: 0x18e18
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
#original file addr: 0x18e38
    set_current_function("chr_set_wind_influence")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(162), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_wind_influence

    Command("Cmd_characters_A2", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18e5d
    set_current_function("chr_set_shadow_offset")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(199), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions chr_set_shadow_offset

    Command("Cmd_characters_C7", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18e78
    set_current_function("party_is_join")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(12), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions party_is_join

    Command("Cmd_party_05", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", LoadResult(0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18e8f
    set_current_function("camera_set_calc_mode")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(2), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions camera_set_calc_mode

    Command("Cmd_camera_0E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18eaa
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
#original file addr: 0x18ee3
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
#original file addr: 0x18f17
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
#original file addr: 0x18f36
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
#original file addr: 0x18f4e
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
#original file addr: 0x18f72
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
#original file addr: 0x18f7f
    set_current_function("event_reset_allskip")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(3), UNDEF(0x0), INT(27), UNDEF(0x0)],
    )

#Instructions event_reset_allskip

    Command("Cmd_event_1B", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18f8c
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
#original file addr: 0x18fac
    set_current_function("fade_wait_capture")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

#Instructions fade_wait_capture

    Command("Cmd_unknown_1_event_02", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18fb9
    set_current_function("mes_subtitle_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_subtitle_close_wait

    Command("Cmd_text_07", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18fcf
    set_current_function("mes_effect_coordinate")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_effect_coordinate

    Command("Cmd_text_0E", [LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_3", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18fef
    set_current_function("mes_effect_close_wait")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(15), UNDEF(0x0)],
    )

#Instructions mes_effect_close_wait

    Command("Cmd_text_0F", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x18ffc
    set_current_function("mes_set_auto")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions mes_set_auto

    Command("Cmd_text_10", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19012
    set_current_function("sound_stop_bgm")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(6), UNDEF(0x0), INT(30), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions sound_stop_bgm

    Command("Cmd_sound_1E", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1902d
    set_current_function("SOUND_PLAY_BGM")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(65535), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), 'sound.PlayBGM', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions SOUND_PLAY_BGM

    Command("Cmd_system_03", [INT(65535), LoadVar("PARAM_0"), 'sound.PlayBGM', LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1906d
    set_current_function("portrait_create")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_create

    Command("Cmd_portraits_00", [LoadVar("PARAM_6"), LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x190a1
    set_current_function("portrait_release")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_release

    Command("Cmd_portraits_01", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x190b7
    set_current_function("portrait_show")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_show

    Command("Cmd_portraits_02", [LoadVar("PARAM_0")])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x190cd
    set_current_function("portrait_set_alpha")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_alpha

    Command("Cmd_portraits_05", [LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x190f2
    set_current_function("portrait_set_pos")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_pos

    Command("Cmd_portraits_07", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1911c
    set_current_function("portrait_set_scale")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(18), UNDEF(0x0), INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions portrait_set_scale

    Command("Cmd_portraits_08", [LoadVar("PARAM_4"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19146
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
#original file addr: 0x1915c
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
#original file addr: 0x1917c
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
#original file addr: 0x191a1
    set_current_function("ui_open_phone_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_open_phone_cutin

    Command("Cmd_ui_0C", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_0"), LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1")])
    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x191d0
    set_current_function("ui_close_cutin")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(23), UNDEF(0x0), INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions ui_close_cutin

    Command("Cmd_ui_12", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x191eb
    set_current_function("CROSS_FADE")
    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 98,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions CROSS_FADE

    CallFunction("fade_in", [LoadVar("PARAM_0"), INT(2), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait_capture", [])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1922b
    set_current_function("DOF_ON")
    add_struct(
	id = 116,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 117,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 115,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

#Instructions DOF_ON

    CallFunction("screen_dof_set_enable", [INT(1)])
    JumpWhenFalse("Loc_0", equal(LoadVar("PARAM_0"), INT(0)))
    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_1"), add(LoadVar("PARAM_1"), multiply(LoadVar("PARAM_1"), FLOAT(0.09999999403953552))), FLOAT(0.0), INT(3)])
    JUMP('Loc_1')

    Label("Loc_0")

    CallFunction("screen_dof_set_focus_range", [LoadVar("PARAM_0"), LoadVar("PARAM_1"), FLOAT(0.0), INT(3)])

    Label("Loc_1")

    CallFunction("screen_dof_set_blur_level", [INT(3), FLOAT(0.0), INT(3)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x192d9
    set_current_function("CHR_HEAD_YES")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headyes', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_YES

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headyes', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1930f
    set_current_function("CHR_HEAD_NO")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'system.FC_Headno', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_HEAD_NO

    Command("Cmd_system_03", [LoadVar("PARAM_4"), INT(0), 'system.FC_Headno', LoadVar("PARAM_3"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19345
    set_current_function("CHR_LOOK_RESET")
    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions CHR_LOOK_RESET

    CallFunction("chr_look_reset", [LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    CallFunction("chr_look_dir", [LoadVar("PARAM_1"), FLOAT(0.0), FLOAT(0.0), LoadVar("PARAM_0")])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1938e
    set_current_function("PARTY_FACE")
    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(15), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(9), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(8), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(63), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(62), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(107), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(12), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(13), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(7), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(14), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(112), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(17), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(18), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(149), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(151), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(152), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(20), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(21), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(169), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(23), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(24), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(173), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(183), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 108,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 67,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(121), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PARTY_FACE

    CallFunction("party_is_join", [INT(0), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(0)])
    JumpWhenFalse("Loc_2", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(0), LoadVar("PARAM_0")])

    Label("Loc_2")

    CallFunction("party_is_join", [INT(15), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(15)])
    JumpWhenFalse("Loc_3", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(15), LoadVar("PARAM_0")])

    Label("Loc_3")

    CallFunction("party_is_join", [INT(1), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(1)])
    JumpWhenFalse("Loc_4", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(1), LoadVar("PARAM_0")])

    Label("Loc_4")

    CallFunction("party_is_join", [INT(2), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(2)])
    JumpWhenFalse("Loc_5", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(2), LoadVar("PARAM_0")])

    Label("Loc_5")

    CallFunction("party_is_join", [INT(3), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(3)])
    JumpWhenFalse("Loc_6", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(3), LoadVar("PARAM_0")])

    Label("Loc_6")

    CallFunction("party_is_join", [INT(6), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(6)])
    JumpWhenFalse("Loc_7", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(6), LoadVar("PARAM_0")])

    Label("Loc_7")

    CallFunction("party_is_join", [INT(4), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(4)])
    JumpWhenFalse("Loc_8", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(4), LoadVar("PARAM_0")])

    Label("Loc_8")

    CallFunction("party_is_join", [INT(10), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(10)])
    JumpWhenFalse("Loc_9", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(10), LoadVar("PARAM_0")])

    Label("Loc_9")

    CallFunction("party_is_join", [INT(5), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(5)])
    JumpWhenFalse("Loc_10", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(5), LoadVar("PARAM_0")])

    Label("Loc_10")

    CallFunction("party_is_join", [INT(11), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(11)])
    JumpWhenFalse("Loc_11", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(11), LoadVar("PARAM_0")])

    Label("Loc_11")

    CallFunction("party_is_join", [INT(9), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(9)])
    JumpWhenFalse("Loc_12", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(9), LoadVar("PARAM_0")])

    Label("Loc_12")

    CallFunction("party_is_join", [INT(8), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(8)])
    JumpWhenFalse("Loc_13", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(8), LoadVar("PARAM_0")])

    Label("Loc_13")

    CallFunction("party_is_join", [INT(63), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(63)])
    JumpWhenFalse("Loc_14", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(63), LoadVar("PARAM_0")])

    Label("Loc_14")

    CallFunction("party_is_join", [INT(62), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(62)])
    JumpWhenFalse("Loc_15", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(62), LoadVar("PARAM_0")])

    Label("Loc_15")

    CallFunction("party_is_join", [INT(107), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(107)])
    JumpWhenFalse("Loc_16", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(107), LoadVar("PARAM_0")])

    Label("Loc_16")

    CallFunction("party_is_join", [INT(12), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(12)])
    JumpWhenFalse("Loc_17", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(12), LoadVar("PARAM_0")])

    Label("Loc_17")

    CallFunction("party_is_join", [INT(13), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(13)])
    JumpWhenFalse("Loc_18", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(13), LoadVar("PARAM_0")])

    Label("Loc_18")

    CallFunction("party_is_join", [INT(7), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(7)])
    JumpWhenFalse("Loc_19", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(7), LoadVar("PARAM_0")])

    Label("Loc_19")

    CallFunction("party_is_join", [INT(14), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(14)])
    JumpWhenFalse("Loc_20", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(14), LoadVar("PARAM_0")])

    Label("Loc_20")

    CallFunction("party_is_join", [INT(112), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(112)])
    JumpWhenFalse("Loc_21", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(112), LoadVar("PARAM_0")])

    Label("Loc_21")

    CallFunction("party_is_join", [INT(159), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(159)])
    JumpWhenFalse("Loc_22", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(159), LoadVar("PARAM_0")])

    Label("Loc_22")

    CallFunction("party_is_join", [INT(17), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(17)])
    JumpWhenFalse("Loc_23", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(17), LoadVar("PARAM_0")])

    Label("Loc_23")

    CallFunction("party_is_join", [INT(18), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(18)])
    JumpWhenFalse("Loc_24", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(18), LoadVar("PARAM_0")])

    Label("Loc_24")

    CallFunction("party_is_join", [INT(19), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(19)])
    JumpWhenFalse("Loc_25", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(19), LoadVar("PARAM_0")])

    Label("Loc_25")

    CallFunction("party_is_join", [INT(149), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(149)])
    JumpWhenFalse("Loc_26", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(149), LoadVar("PARAM_0")])

    Label("Loc_26")

    CallFunction("party_is_join", [INT(151), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(151)])
    JumpWhenFalse("Loc_27", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(151), LoadVar("PARAM_0")])

    Label("Loc_27")

    CallFunction("party_is_join", [INT(152), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(152)])
    JumpWhenFalse("Loc_28", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(152), LoadVar("PARAM_0")])

    Label("Loc_28")

    CallFunction("party_is_join", [INT(20), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(20)])
    JumpWhenFalse("Loc_29", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(20), LoadVar("PARAM_0")])

    Label("Loc_29")

    CallFunction("party_is_join", [INT(22), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(22)])
    JumpWhenFalse("Loc_30", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(22), LoadVar("PARAM_0")])

    Label("Loc_30")

    CallFunction("party_is_join", [INT(21), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(21)])
    JumpWhenFalse("Loc_31", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(21), LoadVar("PARAM_0")])

    Label("Loc_31")

    CallFunction("party_is_join", [INT(169), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(169)])
    JumpWhenFalse("Loc_32", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(169), LoadVar("PARAM_0")])

    Label("Loc_32")

    CallFunction("party_is_join", [INT(23), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(23)])
    JumpWhenFalse("Loc_33", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(23), LoadVar("PARAM_0")])

    Label("Loc_33")

    CallFunction("party_is_join", [INT(24), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(24)])
    JumpWhenFalse("Loc_34", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(24), LoadVar("PARAM_0")])

    Label("Loc_34")

    CallFunction("party_is_join", [INT(173), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(173)])
    JumpWhenFalse("Loc_35", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(173), LoadVar("PARAM_0")])

    Label("Loc_35")

    CallFunction("party_is_join", [INT(183), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(183)])
    JumpWhenFalse("Loc_36", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(183), LoadVar("PARAM_0")])

    Label("Loc_36")

    CallFunction("party_is_join", [INT(121), INT(-1)])
    AssignVar("VAR_1", LoadResult(0))
    CallFunction("chr_is_exist", [INT(121)])
    JumpWhenFalse("Loc_37", or2(TopVar("VAR_1"), LoadResult(0)))
    CallFunction("chr_face", [INT(121), LoadVar("PARAM_0")])

    Label("Loc_37")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19f69
    set_current_function("CHR_SHOW")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_SHOW

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_reset_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19fa8
    set_current_function("CHR_ERASE")
    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0)],
    )

#Instructions CHR_ERASE

    CallFunction("chr_stop_move", [LoadVar("PARAM_0"), INT(0)])
    CallFunction("chr_set_flag", [LoadVar("PARAM_0"), INT(2)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x19fe7
    set_current_function("PTRT_LOAD")
    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

#Instructions PTRT_LOAD

    CallFunction("portrait_create", [LoadVar("PARAM_1"), LoadVar("PARAM_0"), INT(-1), INT(-1), INT(-1), INT(-1), INT(1)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a029
    set_current_function("PTRT_SHOW")
    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1024), UNDEF(0x0), INT(-1), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(1.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 113,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_SHOW

    CallFunction("portrait_set_pos", [LoadVar("PARAM_3"), INT(1024), INT(-1), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [LoadVar("PARAM_3")])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_set_alpha", [LoadVar("PARAM_3"), FLOAT(1.0), LoadVar("PARAM_2"), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), LoadVar("PARAM_1"), LoadVar("PARAM_1"), INT(0), INT(0)])
    CallFunction("portrait_set_scale", [LoadVar("PARAM_3"), INT(1), INT(1), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_4", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a114
    set_current_function("PTRT_ERASE")
    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2)],
    )

#Instructions PTRT_ERASE

    CallFunction("portrait_set_alpha", [LoadVar("PARAM_1"), FLOAT(0.0), LoadVar("PARAM_0"), INT(0)])
    AssignVar("VAR_2", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a144
    set_current_function("MAPOBJ_DISABLE")
    add_struct(
	id = 99,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(2048), UNDEF(0x0)],
    )

#Instructions MAPOBJ_DISABLE

    CallFunction("map_obj_set_flag", [LoadVar("PARAM_0"), INT(2048)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a169
    set_current_function("SHOW_EYECATCH")
    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4901', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4902', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4903', UNDEF(0x0)],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4900', UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

#Instructions SHOW_EYECATCH

    CallFunction("event_reset_allskip", [])
    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    JumpWhenFalse("Loc_38", equal(LoadVar("PARAM_0"), INT(1)))
    CallFunction("portrait_create", [INT(30), 'vis3_4901', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_39')

    Label("Loc_38")

    JumpWhenFalse("Loc_40", equal(LoadVar("PARAM_0"), INT(2)))
    CallFunction("portrait_create", [INT(30), 'vis3_4902', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_39')

    Label("Loc_40")

    JumpWhenFalse("Loc_41", equal(LoadVar("PARAM_0"), INT(3)))
    CallFunction("portrait_create", [INT(30), 'vis3_4903', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    JUMP('Loc_39')

    Label("Loc_41")

    CallFunction("portrait_create", [INT(30), 'vis3_4900', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])

    Label("Loc_39")

    CallFunction("portrait_set_pos", [INT(30), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("portrait_set_alpha", [INT(30), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_release", [INT(30)])
    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a3c3
    set_current_function("CHR_SET_CAR_RIDE")
    add_struct(
	id = 87,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 79,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions CHR_SET_CAR_RIDE

    CallFunction("chr_set_wind_influence", [LoadVar("PARAM_6"), FLOAT(0.0), INT(0), INT(3)])
    CallFunction("chr_set_dynamic_bone_move_sensitivity", [LoadVar("PARAM_6"), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_3"), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_6"), INT(10), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a483
    set_current_function("CHR_SET_BIKE_RIDE")
    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2), UNDEF(0x0), UNDEF(0x2)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 74,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(10), UNDEF(0x0)],
    )

#Instructions CHR_SET_BIKE_RIDE

    CallFunction("chr_attach_chr", [LoadVar("PARAM_5"), LoadVar("PARAM_4"), LoadVar("PARAM_6"), LoadVar("PARAM_2"), LoadVar("PARAM_1"), LoadVar("PARAM_0")])
    Command("SetAnimation", [LoadVar("PARAM_6"), INT(2), LoadVar("PARAM_3"), FLOAT(0.0), FLOAT(1.0), INT(0)])
    CallFunction("chr_reset_dynamic_bone", [LoadVar("PARAM_6"), INT(10), INT(1)])
    AssignVar("VAR_7", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a503
    set_current_function("Init")
    add_struct(
	id = 100,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-30.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

#Instructions Init

    CallFunction("map_start_loop_move", [FLOAT(-30.0), FLOAT(0.5)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a527
    set_current_function("Reinit")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['system.OnMapReinit', UNDEF(0x0)],
    )

#Instructions Reinit

    CallFunctionFromAnotherScript("system", "OnMapReinit", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1a53f
    set_current_function("MoveCar_L1100")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40868), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40869), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40872), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40873), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40874), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

#Instructions MoveCar_L1100

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40868), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40869), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40872), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40873), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40874), 'vcar022', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40868), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40869), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40872), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40873), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40874), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40868), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40869), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_3_3_Lane', INT(5), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_3_3_Lane', INT(5), FLOAT(0.8999998569488525)])
    Command("Cmd_system_03", [INT(40872), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.5999999046325684)])
    Command("Cmd_system_03", [INT(40873), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40874), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.7999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1aae8
    set_current_function("MoveCar_L1100_VanCar4")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40868), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40869), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40872), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40873), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40874), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

#Instructions MoveCar_L1100_VanCar4

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40868), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40869), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40872), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40873), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40874), 'vcar022', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40868), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40869), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40872), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40873), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40874), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40868), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40869), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_3_3_Lane', INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_3_3_Lane', INT(4), FLOAT(0.8999998569488525)])
    Command("Cmd_system_03", [INT(40872), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.5999999046325684)])
    Command("Cmd_system_03", [INT(40873), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40874), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.7999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b091
    set_current_function("MoveCar_L1100_Morning")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40868), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40869), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40872), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40873), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0)],
    )

#Instructions MoveCar_L1100_Morning

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40868), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40869), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40872), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40873), 'vcar040', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40868), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40869), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40872), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40873), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40868), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40869), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40872), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.5999999046325684)])
    Command("Cmd_system_03", [INT(40873), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(1.799999713897705)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b41e
    set_current_function("MoveCar_L1100_EV_04_00_00")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40868), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40869), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40872), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40873), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(1.799999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40874), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

#Instructions MoveCar_L1100_EV_04_00_00

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40868), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40869), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40872), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40873), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40874), 'vcar022', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40868), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40869), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40872), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40873), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40874), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40868), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40869), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_3_3_Lane', INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_3_3_Lane', INT(4), FLOAT(0.8999998569488525)])
    Command("Cmd_system_03", [INT(40872), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(0.5999999046325684)])
    Command("Cmd_system_03", [INT(40873), INT(0), 'system.MoveCar_3_3_Lane', INT(6), FLOAT(1.799999713897705)])
    Command("Cmd_system_03", [INT(40874), INT(0), 'system.MoveCar_3_3_Lane', INT(5), FLOAT(0.7999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1b8ef
    set_current_function("MoveCar_L1100_2")
    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0), 'vcar061', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0), 'vcar041', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), 'vcar020', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0), 'vcar021', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0), 'vcar040', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0), 'vcar022', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40862), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40863), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40864), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40865), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40866), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40867), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40868), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40869), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40862), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40863), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40864), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40865), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40866), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40867), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40868), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40869), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40872), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40873), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(40874), UNDEF(0x0), INT(0), UNDEF(0x0), 'system.MoveCar_3_3_Lane', UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

#Instructions MoveCar_L1100_2

    CallFunction("begin_async", [INT(0)])
    CallFunction("chr_create", [INT(40862), 'vcar061', '', INT(0)])
    CallFunction("chr_create", [INT(40863), 'vcar041', '', INT(0)])
    CallFunction("chr_create", [INT(40864), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40865), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40866), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40867), 'vcar022', '', INT(0)])
    CallFunction("chr_create", [INT(40868), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40869), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40870), 'vcar020', '', INT(0)])
    CallFunction("chr_create", [INT(40871), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40872), 'vcar021', '', INT(0)])
    CallFunction("chr_create", [INT(40873), 'vcar040', '', INT(0)])
    CallFunction("chr_create", [INT(40874), 'vcar022', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(40862), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40863), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40864), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40865), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40866), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40867), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40868), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40869), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40870), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40871), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40872), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40873), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40874), INT(0), INT(0)])
    Command("Cmd_system_03", [INT(40862), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.0)])
    Command("Cmd_system_03", [INT(40863), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40864), INT(0), 'system.MoveCar_3_3_Lane', INT(1), FLOAT(0.6999998092651367)])
    Command("Cmd_system_03", [INT(40865), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40866), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.3999999761581421)])
    Command("Cmd_system_03", [INT(40867), INT(0), 'system.MoveCar_3_3_Lane', INT(2), FLOAT(0.7999999523162842)])
    Command("Cmd_system_03", [INT(40868), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.19999998807907104)])
    Command("Cmd_system_03", [INT(40869), INT(0), 'system.MoveCar_3_3_Lane', INT(3), FLOAT(0.5)])
    Command("Cmd_system_03", [INT(40870), INT(0), 'system.MoveCar_3_3_Lane', INT(5), FLOAT(0.2999999523162842)])
    Command("Cmd_system_03", [INT(40871), INT(0), 'system.MoveCar_3_3_Lane', INT(5), FLOAT(0.8999998569488525)])
    Command("Cmd_system_03", [INT(40872), INT(0), 'system.MoveCar_3_3_Lane', INT(4), FLOAT(0.5999999046325684)])
    Command("Cmd_system_03", [INT(40873), INT(0), 'system.MoveCar_3_3_Lane', INT(4), FLOAT(0.09999999403953552)])
    Command("Cmd_system_03", [INT(40874), INT(0), 'system.MoveCar_3_3_Lane', INT(4), FLOAT(0.7999999523162842)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1be98
    set_current_function("EV_03C_01_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(903), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03C_01_00

    CallFunction("EVENT_BEGIN", [INT(903)])
    CallFunction("camera_lookat", [FLOAT(0.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), FLOAT(0.0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("end_async", [])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1bfc7
    set_current_function("EV_03C_01_00_END")
    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5019), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['insa_09', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03C_01_00_END

    CallFunction("SOUND_PLAY_BGM", [INT(5019), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    CallFunction("movie_play", ['insa_09', INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("movie_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x1c0cc
    set_current_function("EV_03C_01_01")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(904), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.885000228881836), UNDEF(0x0), FLOAT(1.5199999809265137), UNDEF(0x0), FLOAT(1.0239996910095215), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.61199951171875), UNDEF(0x0), FLOAT(1.2049999237060547), UNDEF(0x0), FLOAT(-4.142000198364258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'vis3_13c0', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_3c01', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'svis3_3c01_01', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'svis3_3c02', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(186), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(186), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 36,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(186), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10003), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['tower', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'Spine2', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10003), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachPhone', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachEqu0313Head', UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.7769994735717773), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(5.858999252319336), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.557999849319458), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.373998641967773), UNDEF(0x0), FLOAT(1.2129998207092285), UNDEF(0x0), FLOAT(-0.1119999885559082), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(61100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.844999313354492), UNDEF(0x0), FLOAT(1.2979998588562012), UNDEF(0x0), FLOAT(-0.12999999523162842), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(35.489990234375), UNDEF(0x0), FLOAT(17.263999938964844), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1609997749328613), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.806999206542969), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0), FLOAT(-0.07899999618530273), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(37.80198669433594), UNDEF(0x0), FLOAT(13.43899917602539), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1689996719360352), UNDEF(0x0), INT(3), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2229995727539062), UNDEF(0x0), FLOAT(1.5720000267028809), UNDEF(0x0), FLOAT(0.5089998245239258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-3.035999298095703), UNDEF(0x0), FLOAT(-129.83599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8769998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s10]#M_0#B[#70s03]>', UNDEF(0x0), "All right, let's go over this again. Right now, we're", UNDEF(0x0), INT(10), UNDEF(0x0), 'headed to Anchorville.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s10]#M_0#B[#70s30]>', UNDEF(0x0), "It's a regional town right smack at the midpoint", UNDEF(0x0), INT(10), UNDEF(0x0), 'between the capital, Oración, and Messeldam.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.290999412536621), UNDEF(0x0), FLOAT(1.5779995918273926), UNDEF(0x0), FLOAT(0.48500001430511475), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.07599997520446777), UNDEF(0x0), FLOAT(-100.07598876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8409998416900635), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2829999923706055), UNDEF(0x0), FLOAT(1.5729999542236328), UNDEF(0x0), FLOAT(0.5309998989105225), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "The population's somewhere around 120,000. Not", UNDEF(0x0), INT(10), UNDEF(0x0), 'too big, not too small. Lots of big companies from', UNDEF(0x0), INT(10), UNDEF(0x0), 'the city have branches there.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "Things have gotten more modern, but they've kept", UNDEF(0x0), INT(10), UNDEF(0x0), 'that rustic, medieval style. Plenty of tourists stop by', UNDEF(0x0), INT(10), UNDEF(0x0), 'on their way through.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s98]#M_0#B[003]>', UNDEF(0x0), "How should I put it? It's like the perfect little town.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.203000068664551), UNDEF(0x0), FLOAT(1.4559998512268066), UNDEF(0x0), FLOAT(-0.6079998016357422), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.643999099731445), UNDEF(0x0), FLOAT(-161.43597412109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8439998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_A#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 10,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 12,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "That IS my hometown you're talking about. You", UNDEF(0x0), INT(10), UNDEF(0x0), 'know that, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Not that you missed the mark in any way.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.7849998474121094), UNDEF(0x0), FLOAT(1.4619998931884766), UNDEF(0x0), FLOAT(-1.0049996376037598), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.432999610900879), UNDEF(0x0), FLOAT(142.45196533203125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3619999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[#70s10]#M_0#B_0>', UNDEF(0x0), "There's also a service area and a depot on the", UNDEF(0x0), INT(10), UNDEF(0x0), 'outskirts.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#70s110[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[#70s10[autoE0]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[#70s10[autoE0]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "And the town's even got a hospital, which brings", UNDEF(0x0), INT(10), UNDEF(0x0), 'people in from all around.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#L_0#G[2]#M_A#B_0>', UNDEF(0x0), 'It must have been a lovely place to grow up, then.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.84999942779541), UNDEF(0x0), FLOAT(1.4539999961853027), UNDEF(0x0), FLOAT(-1.6039996147155762), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1929999589920044), UNDEF(0x0), FLOAT(-131.46795654296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0390000343322754), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "It has been rated as one of the 'Top 10 Places People", UNDEF(0x0), INT(10), UNDEF(0x0), "Want to Live' in the Republic.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[#70s10[autoE0]]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'If I recall, it was due to the comfort, convenience, and', UNDEF(0x0), INT(10), UNDEF(0x0), 'easy access to the capital that it became so popular.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), 'No kidding—being two hours from the capital sure', UNDEF(0x0), INT(10), UNDEF(0x0), 'would be nice.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'But all that is also what makes the place trouble.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.067999839782715), UNDEF(0x0), FLOAT(1.440000057220459), UNDEF(0x0), FLOAT(-0.6970000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1929998397827148), UNDEF(0x0), FLOAT(132.49200439453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3139996528625488), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "You're right. They're used to outsiders, and wouldn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'necessarily take note of any visitors.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "That's true.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.418999671936035), UNDEF(0x0), FLOAT(1.4809999465942383), UNDEF(0x0), FLOAT(-0.5879998207092285), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.9129996299743652), UNDEF(0x0), FLOAT(106.13198852539062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1510000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.427999496459961), UNDEF(0x0), FLOAT(1.4789996147155762), UNDEF(0x0), FLOAT(-0.556999921798706), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniAttachPhone', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55130', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'I bet it would be a lot easier to infiltrate than other', UNDEF(0x0), INT(10), UNDEF(0x0), 'places.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Whether for Ixs, those masked people, or those who', UNDEF(0x0), INT(10), UNDEF(0x0), 'have disappeared...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "It'd be easy for them to take off their masks and", UNDEF(0x0), INT(10), UNDEF(0x0), "pretend they're just traveling through, or stopping for", UNDEF(0x0), INT(10), UNDEF(0x0), 'a business trip.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[9]#M_2#B_0><K>', UNDEF(0x0), "I mean, the town's nice, but it's not THAT nice.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.047999382019043), UNDEF(0x0), FLOAT(1.4719996452331543), UNDEF(0x0), FLOAT(0.3349999189376831), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.192998886108398), UNDEF(0x0), FLOAT(-140.86798095703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.870999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'They have the latest orbal network, too. Because of', UNDEF(0x0), INT(10), UNDEF(0x0), "the hospital and depot, I'd guess.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "We'll want to make sure nothing's lying in wait for us", UNDEF(0x0), INT(10), UNDEF(0x0), 'as soon as we arrive.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#70s32]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[#70s32]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0><KR>', UNDEF(0x0), "I can help with that. There's something else I'm", UNDEF(0x0), INT(10), UNDEF(0x0), 'hoping to look into as well.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3729991912841797), UNDEF(0x0), FLOAT(1.4769997596740723), UNDEF(0x0), FLOAT(-1.5159997940063477), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.592998504638672), UNDEF(0x0), FLOAT(142.1319580078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3420000076293945), UNDEF(0x0), FLOAT(1.4769997596740723), UNDEF(0x0), FLOAT(-1.5399999618530273), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(3), UNDEF(0x0), 'AniDetachPhone', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), "Yesterday's Basel stuff?", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[9]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Yes. It seems like something happened between the', UNDEF(0x0), INT(10), UNDEF(0x0), 'CID and Thors.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0719995498657227), UNDEF(0x0), FLOAT(1.4739999771118164), UNDEF(0x0), FLOAT(-1.7069997787475586), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.8469998836517334), UNDEF(0x0), FLOAT(-145.66796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9809999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0109996795654297), UNDEF(0x0), FLOAT(1.4719996452331543), UNDEF(0x0), FLOAT(-1.6659998893737793), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "They found something below the observatory, and it's", UNDEF(0x0), INT(10), UNDEF(0x0), 'since been cordoned off by the authorities.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "Essy has been saying she can't get in touch with", UNDEF(0x0), INT(10), UNDEF(0x0), "Gran, so she's pretty worried...", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0><K>', UNDEF(0x0), 'Quatre...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "Are you sure you're okay? Coming all this way with", UNDEF(0x0), INT(10), UNDEF(0x0), 'us, I mean...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2729997634887695), UNDEF(0x0), FLOAT(1.4679999351501465), UNDEF(0x0), FLOAT(-1.6729998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0329999923706055), UNDEF(0x0), FLOAT(128.77197265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1440000534057617), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(6), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "I am. After all, I'm also a member of Arkride", UNDEF(0x0), INT(10), UNDEF(0x0), "Solutions. I can't let those masked people just get", UNDEF(0x0), INT(10), UNDEF(0x0), 'away with it.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "Besides, Tausend is looking into it. He'll let me know", UNDEF(0x0), INT(10), UNDEF(0x0), 'what he discovers.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.812999725341797), UNDEF(0x0), FLOAT(1.4529995918273926), UNDEF(0x0), FLOAT(-0.6349999904632568), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.112998962402344), UNDEF(0x0), FLOAT(163.49200439453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.8309998512268066), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s10]#M_2#B[#70s03]>', UNDEF(0x0), 'I see... Just let us know if anything comes up,', UNDEF(0x0), INT(10), UNDEF(0x0), 'all right?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s10]#M_0#B[#70s30]>', UNDEF(0x0), 'Who knows, we might even be able to get an idea', UNDEF(0x0), INT(10), UNDEF(0x0), "next time we're in the Garten.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[#70s10]#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_0#M_A#B_0>', UNDEF(0x0), "I'll be relying on you, then.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.601999282836914), UNDEF(0x0), FLOAT(1.4529995918273926), UNDEF(0x0), FLOAT(-0.7149999141693115), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3929996490478516), UNDEF(0x0), FLOAT(-166.98797607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9749999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[9#50w8[autoE8]]#M_2#B_0>', UNDEF(0x0), "Wouldn't it be better if we just explained what's", UNDEF(0x0), INT(10), UNDEF(0x0), 'going on to the others?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[#70s18]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Nah, forget about it. Everyone's got their own crap", UNDEF(0x0), INT(10), UNDEF(0x0), 'going on.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), "If we overshare, then they'll feel pressured to return", UNDEF(0x0), INT(10), UNDEF(0x0), 'the favor.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.1229991912841797), UNDEF(0x0), FLOAT(1.4499998092651367), UNDEF(0x0), FLOAT(-0.18299996852874756), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8729991912841797), UNDEF(0x0), FLOAT(161.49200439453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3619999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), "You're right. I admit, it is vexing.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E[#70s98]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'Perhaps now is the time for everyone to lay their', UNDEF(0x0), INT(10), UNDEF(0x0), 'cards on the table.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_0#M_0#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[#90s322]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[#90s98]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(19), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Yes... I'm sure we'll be able to talk things through", UNDEF(0x0), INT(10), UNDEF(0x0), 'with them.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "After all, it's Nadia, Swin, Lapis, and Ms. Towa we're", UNDEF(0x0), INT(10), UNDEF(0x0), 'talking about.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[99999992]#M_0#B_0>', UNDEF(0x0), "You're totally right. Not to mention Fie and Altina.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 121,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(2000), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.8079986572265625), UNDEF(0x0), FLOAT(1.5869998931884766), UNDEF(0x0), FLOAT(-0.559999942779541), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.512998580932617), UNDEF(0x0), FLOAT(-148.66796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.190000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[#70s110]#M[2]#B[#70s773]>', UNDEF(0x0), "(...It's impossible to expect Kevin to open up, but", UNDEF(0x0), INT(10), UNDEF(0x0), 'perhaps Celis or Leon. Or even—)', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40207), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#L[#70s10]#G[2]#M_2#B[#70s30]', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 119,
	nb_sth1 = 0x0,
	array2 = [INT(22), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40207), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1489992141723633), UNDEF(0x0), FLOAT(1.4779996871948242), UNDEF(0x0), FLOAT(-0.5590000152587891), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.11299991607666), UNDEF(0x0), FLOAT(-134.98797607421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2100000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(-35), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L[#70s10]#G[2]#M_2#B[#70s06]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36226), UNDEF(0x0), 'Hold up. This could be my mom.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'Spine2', UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousaSit', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[#70s10]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40207), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousaSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2309999465942383), UNDEF(0x0), FLOAT(1.5029997825622559), UNDEF(0x0), FLOAT(-0.13899999856948853), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.112998962402344), UNDEF(0x0), FLOAT(-32.30799865722656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9470000267028809), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40222), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(186), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(186), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36227), UNDEF(0x0), '<C1>Hello, Judith. Are you and your friends already on', UNDEF(0x0), INT(10), UNDEF(0x0), 'the way?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(186), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36228), UNDEF(0x0), '<C1>When do you expect to arrive?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36229), UNDEF(0x0), 'We just passed the first service station, so it should', UNDEF(0x0), INT(10), UNDEF(0x0), 'still be another hour and a half or so.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36230), UNDEF(0x0), 'Have you had any luck with Grammy...?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.12399959564209), UNDEF(0x0), FLOAT(1.5099997520446777), UNDEF(0x0), FLOAT(-0.3859999179840088), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.8069992065429688), UNDEF(0x0), FLOAT(-131.3079833984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.875999927520752), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0959997177124023), UNDEF(0x0), FLOAT(1.5109996795654297), UNDEF(0x0), FLOAT(-0.3529999256134033), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(186), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(186), UNDEF(0x0), '<#E[9#150w8]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36231), UNDEF(0x0), "<C1>No, unfortunately. I haven't been able to get in", UNDEF(0x0), INT(10), UNDEF(0x0), "contact, so I'm checking all of her usual haunts.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36232), UNDEF(0x0), "*sigh* She's always making us worry...", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2739992141723633), UNDEF(0x0), FLOAT(1.4809999465942383), UNDEF(0x0), FLOAT(-0.24799996614456177), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.946000099182129), UNDEF(0x0), FLOAT(1.5819997787475586), UNDEF(0x0), FLOAT(1.1689996719360352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.131999969482422), UNDEF(0x0), FLOAT(1.5369997024536133), UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(186), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemune', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(186), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36233), UNDEF(0x0), '<C1>Anyway, we have rooms prepared for everyone,', UNDEF(0x0), INT(10), UNDEF(0x0), 'and I can make up an early lunch if you need.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(186), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36234), UNDEF(0x0), '<C1>I put out the word about an incoming spriggan, too.', UNDEF(0x0), INT(10), UNDEF(0x0), "If anything comes up, we'll know.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1#70w0]#M_0#B_0>', UNDEF(0x0), "We're in your debt. See you when we get there.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(186), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(186), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneEnd', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(186), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36235), UNDEF(0x0), "<C1>I'll be waiting. Just make sure to drive safe.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(186), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(36236), UNDEF(0x0), '<C1>Later, then.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40223), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.1669998168945312), UNDEF(0x0), FLOAT(1.5149998664855957), UNDEF(0x0), FLOAT(-1.5209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.3279995918273926), UNDEF(0x0), FLOAT(-129.8509521484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8949999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'Spine2', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "Damn... That's one hot mama.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), 'Is she thinking about getting remarried?', UNDEF(0x0), INT(10), UNDEF(0x0), 'Or dating anyone?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.941999912261963), UNDEF(0x0), FLOAT(1.4879999160766602), UNDEF(0x0), FLOAT(-1.2639999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5519998073577881), UNDEF(0x0), FLOAT(-150.531005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.622999668121338), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), 'I tried to get her to think about it, but—', UNDEF(0x0), INT(10), UNDEF(0x0), "Hey! That's my MOTHER!", UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_K#M_6#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.3479995727539062), UNDEF(0x0), FLOAT(1.4439997673034668), UNDEF(0x0), FLOAT(-1.1180000305175781), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.871999740600586), UNDEF(0x0), FLOAT(158.10894775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.440999984741211), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(1), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "You must be worried that you can't reach", UNDEF(0x0), INT(10), UNDEF(0x0), 'Dominique...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[99999998]#M_0#B_0>', UNDEF(0x0), "I've been having the same trouble with Gran...", UNDEF(0x0), INT(10), UNDEF(0x0), 'Though I might be overthinking things.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2669992446899414), UNDEF(0x0), FLOAT(1.5039997100830078), UNDEF(0x0), FLOAT(-0.6069998741149902), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.550999641418457), UNDEF(0x0), FLOAT(-105.71798706054688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8929998874664307), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.2509994506835938), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), FLOAT(-0.5509998798370361), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-25), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0><KR>', UNDEF(0x0), "<C1>For Dominique, it could be as simple as she's out of", UNDEF(0x0), INT(10), UNDEF(0x0), 'the country at the moment.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0><KR>', UNDEF(0x0), "<C1>Don't let it worry you too much.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_0#B_0>', UNDEF(0x0), "Heh. You're right... It wouldn't be the first time she", UNDEF(0x0), INT(10), UNDEF(0x0), 'made us fret and then turned up somewhere', UNDEF(0x0), INT(10), UNDEF(0x0), 'unexpected.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[9]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), "Once, we worried she'd had an accident when she", UNDEF(0x0), INT(10), UNDEF(0x0), 'took the yacht out... Turns out, she was just soaking', UNDEF(0x0), INT(10), UNDEF(0x0), 'up the sun on some southern isle.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.5979995727539062), UNDEF(0x0), FLOAT(1.4519996643066406), UNDEF(0x0), FLOAT(-0.8989999294281006), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.631999969482422), UNDEF(0x0), FLOAT(163.50897216796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1569995880126953), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_A#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_N#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_8#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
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
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(19), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[5]#M_0#B_0>', UNDEF(0x0), "That sounds like Dominique! She's got even better", UNDEF(0x0), INT(10), UNDEF(0x0), 'survival skills than a jaeger!', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Shall I add her to the list along with Professor', UNDEF(0x0), INT(10), UNDEF(0x0), "Hamilton? I'll try and find information on their", UNDEF(0x0), INT(10), UNDEF(0x0), 'whereabouts.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03C_01_01

    CallFunction("EVENT_BEGIN", [INT(904)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.885000228881836), FLOAT(1.5199999809265137), FLOAT(1.0239996910095215), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(8.61199951171875), FLOAT(1.2049999237060547), FLOAT(-4.142000198364258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'vis3_13c0'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_3c01'])
    CallFunction("PTRT_LOAD", [INT(2), 'svis3_3c01_01'])
    CallFunction("PTRT_LOAD", [INT(3), 'svis3_3c02'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(1), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(19), '', '', INT(0)])
    CallFunction("chr_create", [INT(186), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(1), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(19), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(186), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(5), 'chr0006_c05', INT(0)])
    CallFunction("MoveCar_L1100", [])
    CallFunction("chr_set_flag", [INT(10002), INT(16)])
    CallFunction("chr_set_flag", [INT(186), INT(2)])
    CallFunction("chr_set_flag", [INT(40870), INT(2)])
    CallFunction("chr_set_flag", [INT(40871), INT(2)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(19), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(1), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point6', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point8', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(5), INT(10003), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(10003), INT(2), 'AniRun', INT(0)])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010'])
    CallFunction("MAPOBJ_DISABLE", ['tower'])
    CallFunction("chr_face", [INT(0), '#E_0#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_0#M_2#B_0'])
    CallFunction("chr_create_joint_controller", [INT(10), 'Spine2'])
    Command("SetAnimation", [INT(10003), INT(3), 'AniAttachPhone'])
    Command("SetAnimation", [INT(5), INT(3), 'AniAttachEqu0313Head'])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(1), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(2), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(3), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(6), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(4), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(10), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(19), FLOAT(-0.5)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(2.7769994735717773), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(5.858999252319336), FLOAT(0.0), FLOAT(-0.557999849319458), FLOAT(0.0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("DOF_ON", [FLOAT(40.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(4.373998641967773), FLOAT(1.2129998207092285), FLOAT(-0.1119999885559082), INT(4), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(61100)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-3.0), FLOAT(-6.0), FLOAT(-6.0), INT(0)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.844999313354492), FLOAT(1.2979998588562012), FLOAT(-0.12999999523162842), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(35.489990234375), FLOAT(17.263999938964844), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1609997749328613), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(5.806999206542969), FLOAT(1.2319998741149902), FLOAT(-0.07899999618530273), INT(3), INT(0), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(37.80198669433594), FLOAT(13.43899917602539), FLOAT(-0.0), INT(3), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1689996719360352), INT(3), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_stop_se", [INT(40580), FLOAT(0.19999998807907104)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.2229995727539062), FLOAT(1.5720000267028809), FLOAT(0.5089998245239258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-3.035999298095703), FLOAT(-129.83599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8769998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("DOF_ON", [FLOAT(5.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(0), '<#E[#70s10]#M_0#B[#70s03]>', 'Certo, vamos repassar isso. Agora mesmo, estamos', INT(10), 'indo para Anchorville.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(0), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(0), '<#E[#70s10]#M_0#B[#70s30]>', 'É uma cidade regional bem no meio do caminho', INT(10), 'entre a capital, Oración, e Messeldam.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(2.290999412536621), FLOAT(1.5779995918273926), FLOAT(0.48500001430511475), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.07599997520446777), FLOAT(-100.07598876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8409998416900635), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.2829999923706055), FLOAT(1.5729999542236328), FLOAT(0.5309998989105225), INT(20), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', 'A população é de cerca de 120.000. Nem', INT(10), 'muito grande, nem muito pequena. Muitas empresas grandes da', INT(10), 'cidade têm filiais lá.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', 'As coisas ficaram mais modernas, mas mantiveram', INT(10), 'aquele estilo rústico e medieval. Muitos turistas param lá', INT(10), 'enquanto estão de passagem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s98]#M_0#B[003]>', 'Como posso dizer? É tipo a cidadezinha perfeita.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.203000068664551), FLOAT(1.4559998512268066), FLOAT(-0.6079998016357422), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.643999099731445), FLOAT(-161.43597412109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8439998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(19), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(10), '#E_A#M_2#B_0'])
    CallFunction("EMO_MOYA_LOOP", [INT(10), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(3), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(4), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("EMO_STOP", [INT(10)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(10), '<#E[9]#M_2#B_0>', 'É da minha cidade natal que você está falando.', INT(10), 'Você sabe disso, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_0#B_0>', 'Não que você tenha errado em algum ponto.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.7849998474121094), FLOAT(1.4619998931884766), FLOAT(-1.0049996376037598), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.432999610900879), FLOAT(142.45196533203125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3619999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(10), INT(1), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(10), '<#E[#70s10]#M_0#B_0>', 'Tem também uma área de serviço e um depósito nos', INT(10), 'arredores.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E[#70s110[autoE0]]#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E[#70s10[autoE0]]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E[#70s10[autoE0]]#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_0#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(2), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(10), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(10), '<#L_0#G[2]#M_0#B_0>', 'E a cidade tem até um hospital, o que atrai', INT(10), 'pessoas de toda a região.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#L_0#G[2]#M_A#B_0>', 'Deve ter sido um lugar adorável para crescer, então.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.84999942779541), FLOAT(1.4539999961853027), FLOAT(-1.6039996147155762), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.1929999589920044), FLOAT(-131.46795654296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0390000343322754), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(6), INT(4), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(6), '<#E[1]#M_0#B_0>', "Foi classificada como um dos 'Top 10 Lugares Onde as Pessoas", INT(10), "Querem Morar' na República."])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(3), '#E[#70s10[autoE0]]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(1), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(6), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(3), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(6), '<#E_0#M_0#B_0>', 'Se bem me lembro, foi devido ao conforto, conveniência e', INT(10), 'fácil acesso à capital que se tornou tão popular.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E[9]#M_0#B_0>', 'Sem brincadeira—estar a duas horas da capital com certeza', INT(10), 'seria legal.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', 'Mas tudo isso é também o que torna o lugar problemático.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(3.067999839782715), FLOAT(1.440000057220459), FLOAT(-0.6970000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.1929998397827148), FLOAT(132.49200439453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3139996528625488), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(3), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(3), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(3), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', 'Você tem razão. Eles estão acostumados com forasteiros, e não', INT(10), 'necessariamente notariam quaisquer visitantes.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'Isso é verdade.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.5999999046325684)])
    CallFunction("camera_lookat", [FLOAT(3.418999671936035), FLOAT(1.4809999465942383), FLOAT(-0.5879998207092285), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.9129996299743652), FLOAT(106.13198852539062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1510000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.427999496459961), FLOAT(1.4789996147155762), FLOAT(-0.556999921798706), INT(20), INT(2), INT(-1)])
    CallFunction("chr_set_flag", [INT(19), INT(16)])
    CallFunction("chr_set_flag", [INT(10), INT(16)])
    CallFunction("chr_look_reset", [INT(19), INT(0)])
    Command("SetAnimation", [INT(19), INT(3), 'AniAttachPhone', INT(-1), INT(1)])
    Command("SetAnimation", [INT(19), INT(2), 'AniEv55130', INT(-1), INT(1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(0.0)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(1), '<#E[3]#M_2#B_0>', 'Aposto que seria muito mais fácil de se infiltrar do que em outros', INT(10), 'lugares.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_2#M_2#B_0>', 'Seja para o Ixs, aquelas pessoas mascaradas, ou aqueles que', INT(10), 'desapareceram...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(-20), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', 'Seria fácil para eles tirarem as máscaras e', INT(10), 'fingirem que estão apenas de passagem, ou parando para', INT(10), 'uma viagem de negócios.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(10), '<#E[9]#M_2#B_0><K>', 'Digo, a cidade é legal, mas não é TÃO legal assim.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.047999382019043), FLOAT(1.4719996452331543), FLOAT(0.3349999189376831), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.192998886108398), FLOAT(-140.86798095703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.870999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(19), '<#E[3]#M_2#B_0>', 'Eles têm a rede orbal mais recente também. Por causa do', INT(10), 'hospital e do depósito, eu imagino.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_2#B_0>', 'Vamos querer ter certeza de que nada está nos esperando à espreita', INT(10), 'assim que chegarmos.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(1), '#E[#70s32]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E[#70s32]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(1), INT(19), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(19), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(19), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(19), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(19), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(19), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0><KR>', 'Eu posso ajudar com isso. Tem outra coisa que estou', INT(10), 'querendo investigar também.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.3729991912841797), FLOAT(1.4769997596740723), FLOAT(-1.5159997940063477), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.592998504638672), FLOAT(142.1319580078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.3420000076293945), FLOAT(1.4769997596740723), FLOAT(-1.5399999618530273), INT(20), INT(2), INT(-1)])
    Command("SetAnimation", [INT(19), INT(3), 'AniDetachPhone'])
    Command("SetAnimation", [INT(19), INT(2), 'AniEv55020', INT(0)])
    CallFunction("chr_look_chr", [INT(1), INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(3), INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(19), INT(4), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(4), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0><K>', 'O lance de ontem em Basel?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E[9]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', 'Sim. Parece que aconteceu alguma coisa entre a', INT(10), 'CID e a Thors.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [INT(2)])
    CallFunction("camera_lookat", [FLOAT(3.0719995498657227), FLOAT(1.4739999771118164), FLOAT(-1.7069997787475586), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.8469998836517334), FLOAT(-145.66796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9809999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.0109996795654297), FLOAT(1.4719996452331543), FLOAT(-1.6659998893737793), INT(20), INT(2), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(3), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', 'Encontraram algo sob o observatório, e o local foi', INT(10), 'isolado pelas autoridades desde então.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E[9]#M_2#B_0>', 'A Essy tem dito que não consegue falar com a', INT(10), 'Vovó, então ela está bem preocupada...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0><K>', 'Quatre...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_8#M_2#B_0>', 'Tem certeza de que você está bem? Vindo até aqui com', INT(10), 'a gente, digo...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.2729997634887695), FLOAT(1.4679999351501465), FLOAT(-1.6729998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.0329999923706055), FLOAT(128.77197265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1440000534057617), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(4), INT(6), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Estou. Afinal, também sou parte da Soluções', INT(10), 'Arkride. Não posso deixar aquele povo mascarado', INT(10), 'sair impune.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_0#M_A#B_0>', 'Além disso, o Tausend está investigando. Ele vai me', INT(10), 'avisar sobre o que descobrir.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.812999725341797), FLOAT(1.4529995918273926), FLOAT(-0.6349999904632568), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.112998962402344), FLOAT(163.49200439453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.8309998512268066), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[#70s10]#M_2#B[#70s03]>', 'Entendo... Só nos avise se surgir alguma coisa,', INT(10), 'tá bom?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s10]#M_0#B[#70s30]>', 'Quem sabe, a gente até consiga ter uma ideia', INT(10), 'na próxima vez que formos ao Garten.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E[#70s10]#M_A#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_text_06", [INT(4), '<#E_0#M_A#B_0>', 'Conto com você, então.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.601999282836914), FLOAT(1.4529995918273926), FLOAT(-0.7149999141693115), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.3929996490478516), FLOAT(-166.98797607421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9749999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(2), '<#E[9#50w8[autoE8]]#M_2#B_0>', 'Não seria melhor se a gente explicasse o que está', INT(10), 'rolando para os outros?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(3), '#E[#70s18]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(3), INT(2), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(1), INT(2), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(2), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(2), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(10), INT(2), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(2), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.09999999403953552)])
    Command("Cmd_text_06", [INT(3), '<#E_8#M_0#B_0>', 'Nem, esquece. Cada um já tem seus próprios', INT(10), 'problemas pra lidar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E[1]#M_0#B_0>', 'Se falarmos demais, eles vão se sentir pressionados a', INT(10), 'retribuir o favor.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.1229991912841797), FLOAT(1.4499998092651367), FLOAT(-0.18299996852874756), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.8729991912841797), FLOAT(161.49200439453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3619999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_flag", [INT(5), INT(16)])
    Command("Cmd_text_06", [INT(19), '<#E[1]#M_2#B_0>', 'Tem razão. Admito que é frustrante.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(1), INT(19), FLOAT(0.5)])
    CallFunction("chr_face", [INT(1), '#E[#70s98]#M_2#B_0'])
    Command("Cmd_text_06", [INT(19), '<#E_2#M_2#B_0>', 'Talvez agora seja a hora de todo mundo pôr as', INT(10), 'cartas na mesa.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(5), '#E_0#M_0#B[7]'])
    CallFunction("chr_face", [INT(4), '#E[#90s322]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E[#90s98]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(19), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(19), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(6), INT(19), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_0#B_0>', 'Sim... Tenho certeza de que vamos conseguir conversar', INT(10), 'e nos entender com eles.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(1), '<#E_0#M_0#B_0>', 'Afinal, é da Nadia, do Swin, da Lapis e da Srta. Towa', INT(10), 'que estamos falando.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(2), '<#E[99999992]#M_0#B_0>', 'Você tem toda razão. Sem falar na Fie e na Altina.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(0)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-6.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_set_filter", [INT(22), INT(0), INT(0), INT(2000), FLOAT(0.5999999046325684), INT(0)])
    CallFunction("camera_lookat", [FLOAT(5.8079986572265625), FLOAT(1.5869998931884766), FLOAT(-0.559999942779541), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.512998580932617), FLOAT(-148.66796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.190000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E[#70s110]#M[2]#B[#70s773]>', '(...É impossível esperar que o Kevin se abra, mas', INT(10), 'talvez a Celis ou o Leon. Ou até—)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(40207), FLOAT(3.0), INT(0), FLOAT(0.0), FLOAT(1.0), INT(22), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(19), '#L_0#G[2]#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#L[#70s10]#G[2]#M_2#B[#70s30]'])
    CallFunction("EMO_PA", [INT(5), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunction("sound_stop_se", [INT(40580), FLOAT(0.19999998807907104)])
    CallFunction("sound_mute_filter", [INT(22), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("sound_set_se_volume", [INT(40207), FLOAT(0.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat", [FLOAT(2.1489992141723633), FLOAT(1.4779996871948242), FLOAT(-0.5590000152587891), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.11299991607666), FLOAT(-134.98797607421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2100000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(1), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(2), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(3), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(6), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(4), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_chr", [INT(19), INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.3999999761581421)])
    CallFunction("chr_look_dir", [INT(10), INT(-15), INT(-35), FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(10), '<#L[#70s10]#G[2]#M_2#B[#70s06]>', INT(11), INT(36226), 'Espera aí. Pode ser minha mãe.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_joint_rot", [INT(10), 'Spine2', INT(20), INT(0), INT(0), INT(0), FLOAT(0.5), INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvPhoneSousaSit', INT(-1), INT(1), INT(16)])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(10), '#E[#70s10]#M_2#B_0'])
    CallFunction("chr_look_dir", [INT(10), INT(0), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("sound_stop_se", [INT(40207), FLOAT(0.09999999403953552)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvPhoneSousaSitEnd', INT(-1), INT(1), or1(INT(16), INT(64))])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(2.2309999465942383), FLOAT(1.5029997825622559), FLOAT(-0.13899999856948853), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.112998962402344), FLOAT(-32.30799865722656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9470000267028809), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(1), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(6), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(19), '#E_0#M_0#B_0'])
    CallFunction("chr_set_flag", [INT(2), INT(2)])
    CallFunction("sound_play_se", [INT(40222), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_open_phone_cutin", [INT(1), FLOAT(1.0), INT(186), INT(65535), INT(65535), INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(186), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(36227), '<C1>Alô, Judith. Você e seus amigos já estão a', INT(10), 'caminho?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(186), '<#E_0#M_0#B_0>', INT(11), INT(36228), '<C1>Quando vocês esperam chegar?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_0#M_0#B_0>', INT(11), INT(36229), 'Passamos pelo primeiro posto de serviço, então deve', INT(10), 'levar mais uma hora e meia, mais ou menos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E_2#M_2#B_0>', INT(11), INT(36230), 'Teve alguma sorte com a Vovó...?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.12399959564209), FLOAT(1.5099997520446777), FLOAT(-0.3859999179840088), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.8069992065429688), FLOAT(-131.3079833984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.875999927520752), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.0959997177124023), FLOAT(1.5109996795654297), FLOAT(-0.3529999256134033), INT(20), INT(2), INT(-1)])
    CallFunction("chr_reset_flag", [INT(2), INT(2)])
    CallFunction("CHR_HEAD_NO", [INT(186), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(186), '<#E[9#150w8]#M_0#B_0>', INT(11), INT(36231), '<C1>Não, infelizmente. Não consegui entrar em', INT(10), 'contato, então estou checando os lugares de sempre.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#E[9]#M_2#B_0>', INT(11), INT(36232), '*suspiro* Ela sempre deixa a gente preocupada...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.2739992141723633), FLOAT(1.4809999465942383), FLOAT(-0.24799996614456177), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(2.946000099182129), FLOAT(1.5819997787475586), FLOAT(1.1689996719360352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.131999969482422), FLOAT(1.5369997024536133), FLOAT(-0.171999990940094), INT(20), INT(2), INT(-1)])
    Command("SetAnimation", [INT(186), INT(2), 'AniEvTemune'])
    Command("Cmd_text_06", [INT(186), '<#E_0#M_0#B_0>', INT(11), INT(36233), '<C1>Enfim, temos quartos preparados para todos,', INT(10), 'e posso fazer um almoço mais cedo se precisarem.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(186), '<#E_2#M_0#B_0>', INT(11), INT(36234), '<C1>Também avisei sobre a chegada de um spriggan.', INT(10), 'Se algo acontecer, ficaremos sabendo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    Command("Cmd_text_06", [INT(0), '<#E[1#70w0]#M_0#B_0>', 'Ficamos te devendo essa. A gente se vê quando chegar.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(186), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(186), INT(2), 'AniEvTemuneEnd'])
    Command("Cmd_text_06", [INT(186), '<#E[1]#M_0#B_0>', INT(11), INT(36235), '<C1>Estarei esperando. Só tratem de dirigir com cuidado.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(186), '<#L_0#G[2]#M_0#B_0>', INT(11), INT(36236), '<C1>Até mais, então.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_play_se", [INT(40223), FLOAT(-3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.1669998168945312), FLOAT(1.5149998664855957), FLOAT(-1.5209999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.3279995918273926), FLOAT(-129.8509521484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8949999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_joint_rot", [INT(10), 'Spine2', INT(0), INT(0), INT(0), INT(0), FLOAT(0.5), INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvPhoneLookSitEnd', INT(-1), INT(1), INT(16)])
    Command("Cmd_text_06", [INT(3), '<#E[5]#M_0#B_0>', 'Caramba... Que mamãe gata, hein.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(3), '<#E_8#M_0#B_0>', 'Ela pensa em casar de novo?', INT(10), 'Ou tá namorando alguém?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(1.941999912261963), FLOAT(1.4879999160766602), FLOAT(-1.2639999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.5519998073577881), FLOAT(-150.531005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.622999668121338), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(1), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    Command("Cmd_text_06", [INT(10), '<#E[9]#M_2#B_0>', 'Tentei fazer ela pensar nisso, mas...', INT(10), 'Ei! É da minha MÃE que cê tá falando!'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_face", [INT(10), '#E_K#M_6#B[3]'])
    CallFunction("chr_look_dir", [INT(10), INT(0), INT(90), FLOAT(0.2999999523162842)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(3.3479995727539062), FLOAT(1.4439997673034668), FLOAT(-1.1180000305175781), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.871999740600586), FLOAT(158.10894775390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.440999984741211), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(1), '<#E_8#M_2#B_0>', 'Você deve estar preocupada por não conseguir falar', INT(10), 'com a Dominique...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(10), INT(1), FLOAT(0.5)])
    CallFunction("CHR_HEAD_YES", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(4), '<#E[99999998]#M_0#B_0>', 'Estou com o mesmo problema com a Vovó...', INT(10), 'Embora eu possa estar pensando demais.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(2.2669992446899414), FLOAT(1.5039997100830078), FLOAT(-0.6069998741149902), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.550999641418457), FLOAT(-105.71798706054688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8929998874664307), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.2509994506835938), FLOAT(1.5), FLOAT(-0.5509998798370361), INT(20), INT(2), INT(-1)])
    CallFunction("chr_look_dir", [INT(5), INT(0), INT(-25), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0><KR>', '<C1>No caso da Dominique, pode ser só que ela esteja', INT(10), 'fora do país no momento.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0><KR>', '<C1>Não deixe isso te preocupar muito.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(10), '#E[9]#M_0#B_0'])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(10), INT(5), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_0#B_0>', 'Heh. Tem razão... Não seria a primeira vez que ela', INT(10), 'deixa a gente aflito e aparece num lugar', INT(10), 'inesperado.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.6999998092651367)])
    CallFunction("chr_face", [INT(10), '#E[9]#M_0#B_0'])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    Command("Cmd_text_06", [INT(10), '<#E[9]#M_A#B_0>', 'Uma vez, achamos que ela tinha sofrido um acidente', INT(10), 'de iate... Mas ela só tava curtindo o sol', INT(10), 'numa ilha do sul.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(2.5979995727539062), FLOAT(1.4519996643066406), FLOAT(-0.8989999294281006), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.631999969482422), FLOAT(163.50897216796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1569995880126953), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(0), '#E_A#M_2#B_0'])
    CallFunction("chr_face", [INT(1), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(2), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_N#M_2#B_0'])
    CallFunction("chr_face", [INT(6), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_8#M_A#B_0'])
    CallFunction("chr_face", [INT(19), '#E_8#M_0#B_0'])
    CallFunction("EMO_HIYAASE", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(1), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(2), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(6), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_HIYAASE", [INT(19), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(2), '<#E[5]#M_0#B_0>', 'A cara da Dominique! Ela tem habilidades de', INT(10), 'sobrevivência melhores que as de um jaeger!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_0#M_0#B_0>', 'Devo adicioná-la à lista junto com a Professora', INT(10), 'Hamilton? Vou tentar achar informações sobre o', INT(10), 'paradeiro delas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20a53
    set_current_function("EV_03C_01_01_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EventSkipSound', UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5019), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['insa_10', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_03C_01_01_END

    CallFunctionFromAnotherScript("sound", "EventSkipSound", [])
    CallFunction("SOUND_PLAY_BGM", [INT(5019), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("movie_play", ['insa_10', INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("movie_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("sound_stop_bgm", [INT(2), INT(0)])
    CallFunction("wait", [INT(2)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x20b88
    set_current_function("EV_04_00_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1000), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.375), UNDEF(0x0), FLOAT(-5.1829986572265625), UNDEF(0x0), FLOAT(26.982994079589844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.345996856689453), UNDEF(0x0), FLOAT(19.51799774169922), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(48.79998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e09kmo90', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[7]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[2]#M[E]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['tower', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), FLOAT(0.0599999874830246), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(-0.0599999874830246), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10003), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5149998664855957), UNDEF(0x0), FLOAT(0.29600000381469727), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFSitLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(7.153999328613281), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(3.601999282836914), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.7139997482299805), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), 'e45lig00', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.9189996719360352), UNDEF(0x0), FLOAT(0.37099993228912354), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), 'light_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), 'e45lig00', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.25899994373321533), UNDEF(0x0), FLOAT(0.812999963760376), UNDEF(0x0), FLOAT(0.6940000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), 'light_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 38,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(16.12799835205078), UNDEF(0x0), FLOAT(-5.1829986572265625), UNDEF(0x0), FLOAT(89.9329833984375), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.345996856689453), UNDEF(0x0), FLOAT(19.51799774169922), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), FLOAT(5.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PlayEnvSeEvent', UNDEF(0x0), INT(61100), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40121), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5224), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'July 12th, 10:15AM', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.190999984741211), UNDEF(0x0), FLOAT(1.9459996223449707), UNDEF(0x0), FLOAT(-21.56800079345703), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.791000366210938), UNDEF(0x0), FLOAT(53.82499694824219), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.101999282836914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 125,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40874), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-4.784999847412109), UNDEF(0x0), FLOAT(1.9459996223449707), UNDEF(0x0), FLOAT(-6.33799934387207), UNDEF(0x0), INT(7), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(13.497997283935547), UNDEF(0x0), FLOAT(42.35899353027344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(7), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.101999282836914), UNDEF(0x0), INT(7), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 75,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'Autobahn - Northeastern Route', UNDEF(0x0), INT(10), UNDEF(0x0), '500 selge south of Anchorville', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(2.2360000610351562), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.7139997482299805), UNDEF(0x0), FLOAT(0.09999999403953552), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40171), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'Radio Program', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39301), UNDEF(0x0), '<C1>...And now, a traffic update.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39302), UNDEF(0x0), '<C1>Currently, the autobahns between Edith and', UNDEF(0x0), INT(10), UNDEF(0x0), 'Anchorville, as well as Edith and Langport, appear to', UNDEF(0x0), INT(10), UNDEF(0x0), 'be relatively clear in both directions.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-1.1529998779296875), UNDEF(0x0), FLOAT(1.0920000076293945), UNDEF(0x0), FLOAT(-2.5329999923706055), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(5.883998870849609), UNDEF(0x0), FLOAT(82.46697998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.101999282836914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.3959999084472656), UNDEF(0x0), FLOAT(1.0920000076293945), UNDEF(0x0), FLOAT(-0.15299999713897705), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(5.883998870849609), UNDEF(0x0), FLOAT(82.46697998046875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39303), UNDEF(0x0), '<C1>However, owing to the rocket launch planned for this', UNDEF(0x0), INT(10), UNDEF(0x0), 'afternoon, the outbound route from Edith to Longlai', UNDEF(0x0), INT(10), UNDEF(0x0), 'is currently backed up for 50 selge.', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-12.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.7569999694824219), UNDEF(0x0), FLOAT(1.5419998168945312), UNDEF(0x0), FLOAT(0.5829999446868896), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(1.745999813079834), UNDEF(0x0), FLOAT(17.985000610351562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.559000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.5649998188018799), UNDEF(0x0), FLOAT(1.5419998168945312), UNDEF(0x0), FLOAT(0.6189999580383301), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.8259999752044678), UNDEF(0x0), FLOAT(11.991996765136719), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39304), UNDEF(0x0), '<C1>As this congestion is likely to escalate, and repeat on', UNDEF(0x0), INT(10), UNDEF(0x0), 'the route back this evening, caution is advised for', UNDEF(0x0), INT(10), UNDEF(0x0), 'those heading to eastern Calvard.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40121), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.171999990940094), UNDEF(0x0), FLOAT(1.119999885559082), UNDEF(0x0), FLOAT(1.561999797821045), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(18.061996459960938), UNDEF(0x0), FLOAT(336.10400390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2679996490478516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1739997863769531), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), 'Radio Program', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39305), UNDEF(0x0), "<C1>Next up, we have a report on the Republican Army's", UNDEF(0x0), INT(10), UNDEF(0x0), 'joint mock exercises, also scheduled for today.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M[0]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39306), UNDEF(0x0), '<C1>The Presidential Office states they will be done to', UNDEF(0x0), INT(10), UNDEF(0x0), 'assist Project Startaker—for a prompt response to', UNDEF(0x0), INT(10), UNDEF(0x0), 'falling debris in the event of a failed launch.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 104,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.6539998054504395), UNDEF(0x0), FLOAT(1.4719996452331543), UNDEF(0x0), FLOAT(-0.7719998359680176), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.0209999084472656), UNDEF(0x0), FLOAT(154.0689697265625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1739997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(2.792999267578125), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.1899999976158142), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(-14.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39307), UNDEF(0x0), 'It sounds like the air force and army are finally on the', UNDEF(0x0), INT(10), UNDEF(0x0), "move now that they're just under three hours before", UNDEF(0x0), INT(10), UNDEF(0x0), 'launch.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E[3333332[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39308), UNDEF(0x0), 'Yes... Evidently, we can no longer take these joint', UNDEF(0x0), INT(10), UNDEF(0x0), 'mock exercises at face value.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.6109998226165771), UNDEF(0x0), FLOAT(1.5190000534057617), UNDEF(0x0), FLOAT(-0.5309998989105225), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(6.533998489379883), UNDEF(0x0), FLOAT(206.58197021484375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1739997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(-20), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[7]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39309), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.157999038696289), UNDEF(0x0), FLOAT(1.4759998321533203), UNDEF(0x0), FLOAT(-0.16499996185302734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.795997619628906), UNDEF(0x0), FLOAT(-31.58599853515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9139997959136963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39310), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.27199995517730713), UNDEF(0x0), FLOAT(1.5799999237060547), UNDEF(0x0), FLOAT(-0.3669999837875366), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(3.3969993591308594), UNDEF(0x0), FLOAT(180.13897705078125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9110000133514404), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.8999998569488525), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[888888999998[autoE8]]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39311), UNDEF(0x0), '(Quatre... Judith...)', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[3]#M[2]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39312), UNDEF(0x0), "(*sigh* Can't blame them for getting lost in their", UNDEF(0x0), INT(10), UNDEF(0x0), 'heads after everything they heard.)', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-8.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-2.739999771118164), UNDEF(0x0), FLOAT(1.566999912261963), UNDEF(0x0), FLOAT(0.7009999752044678), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(6.300998687744141), UNDEF(0x0), FLOAT(89.94198608398438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.485999584197998), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(4.382999420166016), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.465999960899353), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(4.340000152587891), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.09000000357627869), UNDEF(0x0), FLOAT(0.0299999937415123), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39313), UNDEF(0x0), 'In any event, time is of the essence right now.', UNDEF(0x0), INT(10), UNDEF(0x0), 'We ought to thank the good inspector for', UNDEF(0x0), INT(10), UNDEF(0x0), 'expediting our transit.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39314), UNDEF(0x0), "<C1>Yeah... This baby'll let us zip down south along the", UNDEF(0x0), INT(10), UNDEF(0x0), 'autobahn, speed limits be damned.', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(-11.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.5979998111724854), UNDEF(0x0), FLOAT(1.9829998016357422), UNDEF(0x0), FLOAT(0.27599990367889404), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(35.03498840332031), UNDEF(0x0), FLOAT(318.531005859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0119996070861816), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.4559999704360962), UNDEF(0x0), FLOAT(1.6369996070861816), UNDEF(0x0), FLOAT(0.5260000228881836), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(3.23799991607666), UNDEF(0x0), FLOAT(179.5589599609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8339998722076416), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E[3]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39315), UNDEF(0x0), 'Just gotta make it back to Edith by around 11.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42066), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.09199997782707214), UNDEF(0x0), FLOAT(0.06099998950958252), UNDEF(0x0), FLOAT(70.3179931640625), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.102999687194824), UNDEF(0x0), FLOAT(181.302978515625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.602996826171875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.11800000071525574), UNDEF(0x0), FLOAT(0.06099998950958252), UNDEF(0x0), FLOAT(-6.119998931884766), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41625), UNDEF(0x0), FLOAT(3.0), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.10999998450279236), UNDEF(0x0), FLOAT(0.06099998950958252), UNDEF(0x0), FLOAT(5.114999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(3.4130001068115234), UNDEF(0x0), FLOAT(0.5490000247955322), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.856998443603516), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.10999998450279236), UNDEF(0x0), FLOAT(0.3609999418258667), UNDEF(0x0), FLOAT(-151.68096923828125), UNDEF(0x0), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(41625), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40872), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(40873), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_00_00

    CallFunction("EVENT_BEGIN", [INT(1000)])
    CallFunction("camera_lookat", [FLOAT(14.375), FLOAT(-5.1829986572265625), FLOAT(26.982994079589844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.345996856689453), FLOAT(19.51799774169922), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(48.79998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e09kmo90', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E[7]#M[2]#B_0'])
    CallFunction("chr_face", [INT(4), '#E[2]#M[E]#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(2), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(3), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(6), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(10), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(11), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(5), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(159), or1(or1(INT(4), INT(8)), INT(16))])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0)])
    Command("SetAnimation", [INT(10003), INT(2), 'AniRun', INT(0)])
    CallFunction("chr_set_flag", [INT(40801), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("MAPOBJ_DISABLE", ['tower'])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(159), INT(10002), 'Ride_Point2', 'AniSitWait', INT(0), FLOAT(-0.19999998807907104), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point3', 'AniSitWait', INT(0), FLOAT(-0.19999998807907104), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point4', 'AniSitWait', INT(0), FLOAT(-0.25), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(11), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point6', 'AniSitWait', FLOAT(0.0599999874830246), FLOAT(-0.19999998807907104), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point8', 'AniEv55020', FLOAT(-0.0599999874830246), INT(0), INT(0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(5), INT(10003), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(10002), 'Ride_Point4', INT(40801), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(0.0), FLOAT(0.5149998664855957), FLOAT(0.29600000381469727), FLOAT(180.0)])
    CallFunction("chr_look_dir", [INT(4), FLOAT(-15.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvKeyboardSit', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvUdegumiFSitLoop', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(11), INT(-15), INT(-20), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(7.153999328613281), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(3.601999282836914), FLOAT(0.0), FLOAT(-2.7139997482299805), FLOAT(1.2319998741149902)])
    CallFunction("chr_attach_load_model", [INT(10002), INT(0), 'e45lig00', INT(0)])
    CallFunction("chr_attach_obj", [INT(10002), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [INT(10002), INT(0), subtract(FLOAT(6.663000106811523), FLOAT(7.153999328613281)), FLOAT(1.9189996719360352), FLOAT(0.37099993228912354), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("chr_attach_play_animeclip", [INT(10002), INT(0), 'light_on', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_attach_load_model", [INT(10003), INT(0), 'e45lig00', INT(0)])
    CallFunction("chr_attach_obj", [INT(10003), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [INT(10003), INT(0), FLOAT(-0.25899994373321533), FLOAT(0.812999963760376), FLOAT(0.6940000057220459), INT(0), INT(0), INT(90), INT(1), INT(1), INT(1)])
    CallFunction("chr_attach_play_animeclip", [INT(10003), INT(0), 'light_on', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("MoveCar_L1100_EV_04_00_00", [])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(159), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(2), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(3), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(6), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(4), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(10), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(11), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(10002), INT(2)])
    CallFunction("chr_set_flag", [INT(0), INT(2)])
    CallFunction("chr_set_flag", [INT(159), INT(2)])
    CallFunction("chr_set_flag", [INT(10), INT(2)])
    CallFunction("chr_set_flag", [INT(4), INT(2)])
    CallFunction("chr_set_flag", [INT(11), INT(2)])
    CallFunction("chr_set_flag", [INT(2), INT(2)])
    CallFunction("chr_set_flag", [INT(3), INT(2)])
    CallFunction("chr_set_flag", [INT(6), INT(2)])
    CallFunction("chr_set_flag", [INT(10003), INT(2)])
    CallFunction("chr_set_flag", [INT(5), INT(2)])
    CallFunction("chr_set_flag", [INT(40801), INT(2)])
    CallFunction("camera_lookat", [FLOAT(16.12799835205078), FLOAT(-5.1829986572265625), FLOAT(89.9329833984375), FLOAT(5.0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.345996856689453), FLOAT(19.51799774169922), FLOAT(-0.0), FLOAT(5.0), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PlayEnvSeEvent", [INT(61100)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-60.0), FLOAT(-6.0), FLOAT(-6.0), INT(0)])
    CallFunction("sound_play_se", [INT(40121), FLOAT(0.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("SOUND_PLAY_BGM", [INT(5224), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    Command("Cmd_text_0D", [INT(500), '12 de julho, 10h15'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(2.190999984741211), FLOAT(1.9459996223449707), FLOAT(-21.56800079345703), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(14.791000366210938), FLOAT(53.82499694824219), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.101999282836914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("terminate", [INT(40870), INT(0)])
    CallFunction("terminate", [INT(40871), INT(0)])
    CallFunction("terminate", [INT(40874), INT(0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_set_flag", [INT(40870), or1(INT(2), INT(1))])
    CallFunction("chr_set_flag", [INT(40871), or1(INT(2), INT(1))])
    CallFunction("chr_set_flag", [INT(40874), or1(INT(2), INT(1))])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-4.0), FLOAT(-10.0), FLOAT(-10.0), INT(0)])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-10.0), INT(3), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-4.784999847412109), FLOAT(1.9459996223449707), FLOAT(-6.33799934387207), INT(7), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(13.497997283935547), FLOAT(42.35899353027344), FLOAT(-0.0), INT(7), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.101999282836914), INT(7), INT(3), INT(-1)])
    CallFunction("chr_reset_flag", [INT(10002), INT(2)])
    CallFunction("chr_reset_flag", [INT(0), INT(2)])
    CallFunction("chr_reset_flag", [INT(159), INT(2)])
    CallFunction("chr_reset_flag", [INT(10), INT(2)])
    CallFunction("chr_reset_flag", [INT(4), INT(2)])
    CallFunction("chr_reset_flag", [INT(11), INT(2)])
    CallFunction("chr_reset_flag", [INT(2), INT(2)])
    CallFunction("chr_reset_flag", [INT(3), INT(2)])
    CallFunction("chr_reset_flag", [INT(6), INT(2)])
    CallFunction("chr_reset_flag", [INT(10003), INT(2)])
    CallFunction("chr_reset_flag", [INT(5), INT(2)])
    CallFunction("chr_reset_flag", [INT(40801), INT(2)])
    Command("Cmd_text_0D", [INT(500), 'Autobahn - Rota Nordeste', INT(10), '500 selges ao sul de Anchorville'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("chr_move_to", [INT(10003), FLOAT(2.2360000610351562), FLOAT(0.0), FLOAT(-2.7139997482299805), FLOAT(0.09999999403953552), FLOAT(0.0), INT(64)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(40171), FLOAT(-20.0), INT(1)])
    CallFunction("mes_set_auto", [INT(1)])
    CallFunction("chr_set_display_name", [INT(11), 'Programa de Rádio'])
    Command("Cmd_text_06", [INT(11), '<#E_2#M[0]#B_0>', INT(11), INT(39301), '<C1>...E agora, as notícias do trânsito.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_0#B_0>', INT(11), INT(39302), '<C1>No momento, as autobahns entre Edith e Anchorville,', INT(10), 'bem como entre Edith e Langport, parecem estar', INT(10), 'relativamente livres em ambas as direções.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-3.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-1.1529998779296875), FLOAT(1.0920000076293945), FLOAT(-2.5329999923706055), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(5.883998870849609), FLOAT(82.46697998046875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.101999282836914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.3959999084472656), FLOAT(1.0920000076293945), FLOAT(-0.15299999713897705), INT(6), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(5.883998870849609), FLOAT(82.46697998046875), FLOAT(-0.0), INT(6), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M[0]#B_0>', INT(11), INT(39303), '<C1>Porém, devido ao lançamento do foguete previsto para', INT(10), 'esta tarde, a rota de saída de Edith para Longlai', INT(10), 'está congestionada por 50 selges.'])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-8.0), INT(3)])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-12.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.7569999694824219), FLOAT(1.5419998168945312), FLOAT(0.5829999446868896), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(1.745999813079834), FLOAT(17.985000610351562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(3.559000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.5649998188018799), FLOAT(1.5419998168945312), FLOAT(0.6189999580383301), INT(6), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(0.8259999752044678), FLOAT(11.991996765136719), FLOAT(-0.0), INT(6), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M[0]#B_0>', INT(11), INT(39304), '<C1>Como é provável que o congestionamento aumente e', INT(10), 'se repita na volta à noite, recomenda-se cautela', INT(10), 'a quem vai para o leste de Calvard.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(11), ''])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(0.2999999523162842)])
    CallFunction("sound_stop_se", [INT(40121), FLOAT(0.2999999523162842)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-6.0), INT(1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.171999990940094), FLOAT(1.119999885559082), FLOAT(1.561999797821045), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(18.061996459960938), FLOAT(336.10400390625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2679996490478516), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1739997863769531), INT(6), INT(3), INT(-1)])
    CallFunction("chr_set_display_name", [INT(11), 'Programa de Rádio'])
    Command("Cmd_text_06", [INT(11), '<#E_2#M[0]#B_0>', INT(11), INT(39305), '<C1>A seguir, temos um relato sobre os exercícios conjuntos', INT(10), 'do Exército Republicano, também agendados para hoje.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E_2#M[0]#B_0>', INT(11), INT(39306), '<C1>O Gabinete Presidencial declara que servirão para', INT(10), 'apoiar o Projeto Startaker: uma resposta rápida a', INT(10), 'detritos em queda no caso de falha no lançamento.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(11), ''])
    CallFunction("mes_set_auto", [INT(0)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.6539998054504395), FLOAT(1.4719996452331543), FLOAT(-0.7719998359680176), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(2.0209999084472656), FLOAT(154.0689697265625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1739997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(3), INT(10), FLOAT(0.0)])
    CallFunction("chr_stop_move", [INT(10003), INT(0)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(2.792999267578125), FLOAT(0.0), FLOAT(-0.1899999976158142), FLOAT(1.2319998741149902)])
    CallFunction("CHR_LOOK_RESET", [INT(11), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("sound_play_se", [INT(42000), FLOAT(-14.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B_0>', INT(11), INT(39307), 'Parece que a força aérea e o exército estão finalmente se', INT(10), 'movendo, agora que faltam menos de três horas para', INT(10), 'o lançamento.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(6), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(6), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(6), '<#E[3333332[autoE2]]#M_2#B_0>', INT(11), INT(39308), 'Sim... Evidentemente, não podemos mais aceitar esses', INT(10), 'exercícios simulados como aparentam ser.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.6109998226165771), FLOAT(1.5190000534057617), FLOAT(-0.5309998989105225), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(6.533998489379883), FLOAT(206.58197021484375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1739997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(10), INT(-10), INT(-20), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(10), '<#E[7]#M[2]#B_0>', INT(11), INT(39309), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(7.157999038696289), FLOAT(1.4759998321533203), FLOAT(-0.16499996185302734), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(10.795997619628906), FLOAT(-31.58599853515625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9139997959136963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("sound_set_se_volume", [INT(42000), FLOAT(-7.0), FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M[2]#B_0>', INT(11), INT(39310), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_set_se_volume", [INT(42000), FLOAT(-10.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.27199995517730713), FLOAT(1.5799999237060547), FLOAT(-0.3669999837875366), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(3.3969993591308594), FLOAT(180.13897705078125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9110000133514404), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_HEAD_NO", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(2), INT(4), FLOAT(0.8999998569488525)])
    Command("Cmd_text_06", [INT(2), '<#E[888888999998[autoE8]]#M[2]#B_0>', INT(11), INT(39311), '(Quatre... Judith...)'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(3), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(3), INT(-10), INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(3), '<#E[3]#M[2]#B_0>', INT(11), INT(39312), '(*suspiro* Não dá pra culpá-los por ficarem pensativos', INT(10), 'depois de tudo o que ouviram.)'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_play_se", [INT(42066), FLOAT(-8.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("sound_stop_se", [INT(42000), FLOAT(0.19999998807907104)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-10.0), INT(0)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-2.739999771118164), FLOAT(1.566999912261963), FLOAT(0.7009999752044678), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(6.300998687744141), FLOAT(89.94198608398438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.485999584197998), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(4.382999420166016), FLOAT(0.0), FLOAT(0.465999960899353), FLOAT(1.2319998741149902)])
    CallFunction("chr_move_to", [INT(10003), FLOAT(4.340000152587891), FLOAT(0.0), FLOAT(0.09000000357627869), FLOAT(0.0299999937415123), FLOAT(0.0), INT(64)])
    CallFunction("CHR_HEAD_YES", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_0#B_0>', INT(11), INT(39313), 'De qualquer forma, o tempo urge.', INT(10), 'Devemos agradecer ao bom inspetor por', INT(10), 'agilizar nossa passagem.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(0), INT(20), INT(-30), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', INT(11), INT(39314), '<C1>Pois é... Essa belezinha vai deixar a gente voar para o', INT(10), 'sul pela autobahn, dane-se o limite de velocidade.'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("sound_set_se_volume", [INT(42066), FLOAT(-11.0), FLOAT(0.19999998807907104)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-60.0), FLOAT(-60.0), FLOAT(-10.0), INT(0)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.5979998111724854), FLOAT(1.9829998016357422), FLOAT(0.27599990367889404), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(35.03498840332031), FLOAT(318.531005859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0119996070861816), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(0), INT(20), INT(0), FLOAT(0.0)])
    CallFunction("chr_face", [INT(0), '#E[1]#M_0#B_0'])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.4559999704360962), FLOAT(1.6369996070861816), FLOAT(0.5260000228881836), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(3.23799991607666), FLOAT(179.5589599609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8339998722076416), INT(0), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(0), INT(-1)])
    CallFunction("CHR_ERASE", [INT(40872)])
    CallFunction("CHR_ERASE", [INT(40873)])
    CallFunction("chr_look_dir", [INT(0), INT(-5), INT(0), FLOAT(0.2999999523162842)])
    CallFunction("chr_face", [INT(0), '#E[3]#M[2]#B_0'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B_0>', INT(11), INT(39315), 'Só temos que voltar pra Edith lá pelas 11.'])
    CallFunction("wait_prompt", [])
    CallFunction("sound_stop_se", [INT(42066), FLOAT(0.19999998807907104)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.09199997782707214), FLOAT(0.06099998950958252), FLOAT(70.3179931640625), INT(0), INT(0), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(2.102999687194824), FLOAT(181.302978515625), FLOAT(-0.0), INT(0), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(9.602996826171875), INT(0), INT(0), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(0), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.11800000071525574), FLOAT(0.06099998950958252), FLOAT(-6.119998931884766), FLOAT(1.5), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("sound_play_se", [INT(41625), FLOAT(3.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(0), ''])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.10999998450279236), FLOAT(0.06099998950958252), FLOAT(5.114999771118164), INT(0), INT(0), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(3.4130001068115234), FLOAT(0.5490000247955322), FLOAT(-0.0), INT(0), INT(0), INT(-1)])
    CallFunction("camera_distance", [FLOAT(8.856998443603516), INT(0), INT(0), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.10999998450279236), FLOAT(0.3609999418258667), FLOAT(-151.68096923828125), FLOAT(6.0), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(2.0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_se", [INT(41625), INT(1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_out", [FLOAT(2.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("CHR_SHOW", [INT(40872)])
    CallFunction("CHR_SHOW", [INT(40873)])
    CallFunction("wait", [INT(1)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x236f6
    set_current_function("EV_04_00_00_END")
    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_00_00_END

    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2371a
    set_current_function("EV_04_00_05")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1005), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.743999481201172), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(-2.9679994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.796999931335449), UNDEF(0x0), FLOAT(-24.967994689941406), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.129999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), 'svis3_4_05', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), 'svis3_4_03', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), 'svis3_4_03_01', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), 'svis3_4_03_02', UNDEF(0x0)],
    )

    add_struct(
	id = 43,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'svis3_4_04', UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6100), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e09kmo90', UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E[7]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[2]#M[E]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6100), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 39,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['tower', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.25), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniEv55020', UNDEF(0x0), FLOAT(-0.06999999284744263), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10003), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.5149998664855957), UNDEF(0x0), FLOAT(0.29600000381469727), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-15.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFSitLoop', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(7.153999328613281), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(3.601999282836914), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-2.7139997482299805), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), 'e45lig00', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.9189996719360352), UNDEF(0x0), FLOAT(0.37099993228912354), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(0), UNDEF(0x0), 'light_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), 'e45lig00', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.25899994373321533), UNDEF(0x0), FLOAT(0.812999963760376), UNDEF(0x0), FLOAT(0.6940000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0), 'light_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.13199996948242188), UNDEF(0x0), FLOAT(3.4369993209838867), UNDEF(0x0), FLOAT(-6.097999572753906), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.7209999561309814), UNDEF(0x0), FLOAT(-37.35899353027344), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.372997283935547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.2869999408721924), UNDEF(0x0), FLOAT(1.6719999313354492), UNDEF(0x0), FLOAT(-5.342998504638672), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(5.62299919128418), UNDEF(0x0), FLOAT(355.5469970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(8), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(14.365997314453125), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(1), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(20), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), 'Jack', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(134), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39339), UNDEF(0x0), "<C8>We'll have Giordano give us a lift back to the capital", UNDEF(0x0), INT(10), UNDEF(0x0), "once we've made sure those Vestiges didn't leave any", UNDEF(0x0), INT(10), UNDEF(0x0), 'nasty surprises behind.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(134), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0), 'Halle', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(135), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39340), UNDEF(0x0), '<C8>We can fill Bermotti in on the details, too, so you', UNDEF(0x0), INT(10), UNDEF(0x0), 'guys just focus on getting to Agnès, okay?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(135), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-1.4099998474121094), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(-2.9679994583129883), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(3.796999931335449), UNDEF(0x0), FLOAT(335.031982421875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.129999160766602), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.7649998664855957), UNDEF(0x0), FLOAT(1.1999998092651367), UNDEF(0x0), FLOAT(-0.7819998264312744), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(3.616999626159668), UNDEF(0x0), FLOAT(343.68994140625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-7.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), 'Leroy', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39341), UNDEF(0x0), '<C8>Me, I plan on hitching a ride myself, right after my', UNDEF(0x0), INT(10), UNDEF(0x0), 'checkup at noon.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(188), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39342), UNDEF(0x0), '<C8>Anything to vamoose before those debt collectors', UNDEF(0x0), INT(10), UNDEF(0x0), 'catch my sce—I mean, uh, to lend you kiddos a', UNDEF(0x0), INT(10), UNDEF(0x0), 'helping hand!', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(188), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(1.36899995803833), UNDEF(0x0), FLOAT(1.5939998626708984), UNDEF(0x0), FLOAT(-1.2919998168945312), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(9.169998168945312), UNDEF(0x0), FLOAT(233.31195068359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3189997673034668), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.8650000095367432), UNDEF(0x0), FLOAT(1.5939998626708984), UNDEF(0x0), FLOAT(-0.16399997472763062), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[1]#M[0]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.25), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(-0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniSitWait', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6100), UNDEF(0x0), 'Shannon', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6100), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39343), UNDEF(0x0), "<C8>Umm... I'm still not quite following, but basically,", UNDEF(0x0), INT(10), UNDEF(0x0), "you've got important business to attend to back in", UNDEF(0x0), INT(10), UNDEF(0x0), 'Edith, right?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6100), UNDEF(0x0), '<#E[5]#M_4#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39344), UNDEF(0x0), "<C8>Safe travels! Let's hang out again the next time you're", UNDEF(0x0), INT(10), UNDEF(0x0), 'in the area, Risette! ♪', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(6100), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.20800000429153442), UNDEF(0x0), FLOAT(1.4619998931884766), UNDEF(0x0), FLOAT(-1.4239997863769531), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(8.336997985839844), UNDEF(0x0), FLOAT(196.876953125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0399999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-4.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_0#M[4]#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39345), UNDEF(0x0), '...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39346), UNDEF(0x0), 'Heh... What my asswipe of a dad does means F-all', UNDEF(0x0), INT(10), UNDEF(0x0), 'to me.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39347), UNDEF(0x0), 'The Oathbreaker pulling his smarmy nose out of our', UNDEF(0x0), INT(10), UNDEF(0x0), 'crap, though? Now that was a twist.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39348), UNDEF(0x0), '...No kidding.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiFSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), 'Harwood the Oathbreaker', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39349), UNDEF(0x0), '<C8>Well, then. With the face beneath the mask', UNDEF(0x0), INT(10), UNDEF(0x0), "confirmed, it's my cue to pack it in and bow out.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39350), UNDEF(0x0), "<C8>Don't take this as your reward for the 4SPG...", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(40), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(104), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39351), UNDEF(0x0), "<C8>...but I'll keep an eye on these parts in case those", UNDEF(0x0), INT(10), UNDEF(0x0), 'dregs try to pull a fast one. For today, at least.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(104), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.576999664306641), UNDEF(0x0), FLOAT(1.565999984741211), UNDEF(0x0), FLOAT(0.4419999122619629), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.4200000762939453), UNDEF(0x0), FLOAT(-23.01799774169922), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1239995956420898), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39352), UNDEF(0x0), "<K>Guy must've had some hangups from his old job at", UNDEF(0x0), INT(10), UNDEF(0x0), 'the Order of the Moonlight Horse.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39353), UNDEF(0x0), '<K>Anyway, sounds like the other Enforcers are in the', UNDEF(0x0), INT(10), UNDEF(0x0), "wings, so we'll let 'em play sentry in the meantime.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.60099983215332), UNDEF(0x0), FLOAT(1.5969996452331543), UNDEF(0x0), FLOAT(0.19900000095367432), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.663999557495117), UNDEF(0x0), FLOAT(1.6599998474121094), UNDEF(0x0), FLOAT(1.1059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.69999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39354), UNDEF(0x0), "On that note, it's a small surprise you opted to tag", UNDEF(0x0), INT(10), UNDEF(0x0), 'along with us.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#E_0#M_0#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.361000061035156), UNDEF(0x0), FLOAT(1.4719996452331543), UNDEF(0x0), FLOAT(0.5239999294281006), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.563999176025391), UNDEF(0x0), FLOAT(1.6349997520446777), UNDEF(0x0), FLOAT(0.9789998531341553), UNDEF(0x0), FLOAT(1.6999998092651367), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 57,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39355), UNDEF(0x0), "Hardly. I'm pretty positive Ixs already skipped town", UNDEF(0x0), INT(10), UNDEF(0x0), 'anyway.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.5839996337890625), UNDEF(0x0), FLOAT(1.5159997940063477), UNDEF(0x0), FLOAT(0.6289999485015869), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.015998840332031), UNDEF(0x0), FLOAT(166.16497802734375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.681999921798706), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(159), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvHookakiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39356), UNDEF(0x0), 'Besides, you put a lotta work in for my request.', UNDEF(0x0), INT(10), UNDEF(0x0), "I've gotta make that up to you on SOME level.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39357), UNDEF(0x0), '<K>Yeah? In that case, the more the merrier.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.302999496459961), UNDEF(0x0), FLOAT(1.429999828338623), UNDEF(0x0), FLOAT(-0.6729998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.4589996337890625), UNDEF(0x0), FLOAT(-150.1719970703125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.2319998741149902), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.19999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39358), UNDEF(0x0), 'A girl of integrity after all, I see.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39359), UNDEF(0x0), "We're happy to have the extra firepower, too!", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[3333331]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39360), UNDEF(0x0), 'Definitely. Right now, getting to Agnès and Renne', UNDEF(0x0), INT(10), UNDEF(0x0), 'takes precedence.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.10999998450279236), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(-0.13799995183944702), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(6.052999496459961), UNDEF(0x0), FLOAT(308.39990234375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0399999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvRyoteAtamaSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvKeyboardSitKeep', UNDEF(0x0), FLOAT(-1.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 124,
	nb_sth1 = 0x0,
	array2 = [INT(42000), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[9]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39361), UNDEF(0x0), 'Bad news, though—both of their Xiphas are', UNDEF(0x0), INT(10), UNDEF(0x0), 'completely isolated from the network.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39362), UNDEF(0x0), 'The only explanation that comes to mind is that', UNDEF(0x0), INT(10), UNDEF(0x0), "they're in some kind of special, signal-restricting", UNDEF(0x0), INT(10), UNDEF(0x0), 'environment.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(30), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39363), UNDEF(0x0), '<K>That figures...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniWait', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.16399997472763062), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(-0.4169999361038208), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(6.224998474121094), UNDEF(0x0), FLOAT(211.490966796875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0399999618530273), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39364), UNDEF(0x0), "It's the same with Grammy. But that aside, Quatre...", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(3), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvUdegumiSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39365), UNDEF(0x0), 'You holding up okay about your own grandma?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(3.601999282836914), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.079999923706055), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.140998840332031), UNDEF(0x0), FLOAT(1.4649996757507324), UNDEF(0x0), FLOAT(-0.3049999475479126), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.862998962402344), UNDEF(0x0), FLOAT(158.81195068359375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.750999927520752), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(2), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuRyoteSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_0#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(-5), UNDEF(0x0), INT(-30), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(-5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[9]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39366), UNDEF(0x0), 'I am... Finding out Kevin has been after her all this', UNDEF(0x0), INT(10), UNDEF(0x0), 'time did come as a shock, obviously...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(-15), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 72,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[33332[autoE2]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39367), UNDEF(0x0), 'But she has more than a few allies... And my gut tells', UNDEF(0x0), INT(10), UNDEF(0x0), 'me Swin and them have their own plans brewing.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[9999998[autoE8]]#M_A#B[003]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39368), UNDEF(0x0), "That being said...I'm not exactly accepting of", UNDEF(0x0), INT(10), UNDEF(0x0), 'everybody on her side.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 44,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.299999237060547), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.5319998264312744), UNDEF(0x0), FLOAT(1.5229997634887695), UNDEF(0x0), FLOAT(-1.2609996795654297), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(4.219999313354492), UNDEF(0x0), FLOAT(210.89300537109375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0039997100830078), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 73,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(3.989999771118164), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.079999923706055), UNDEF(0x0), FLOAT(0.04999999701976776), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(64), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.PortraitSound', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 42,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39369), UNDEF(0x0), 'Quatre...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E[3333332[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39370), UNDEF(0x0), '<C1>The particulars elude us. That is, until you can inquire', UNDEF(0x0), INT(10), UNDEF(0x0), 'about them directly.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 90,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(5.227998733520508), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-4.079999923706055), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.09099999070167542), UNDEF(0x0), FLOAT(1.5029997825622559), UNDEF(0x0), FLOAT(-0.4799998998641968), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.623999834060669), UNDEF(0x0), FLOAT(182.40399169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7969999313354492), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10), UNDEF(0x0), INT(60), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 69,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-40), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvTemuneSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39371), UNDEF(0x0), 'My thoughts exactly.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E[1]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39372), UNDEF(0x0), "I have a hunch we'll get a chance to make contact", UNDEF(0x0), INT(10), UNDEF(0x0), 'after the launch is over, one way or another.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.112998962402344), UNDEF(0x0), FLOAT(1.5029997825622559), UNDEF(0x0), FLOAT(-0.4789999723434448), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1529998779296875), UNDEF(0x0), FLOAT(173.7769775390625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneSousaSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39373), UNDEF(0x0), 'Yang and Essy are probably ready to act, too, so...', UNDEF(0x0), INT(10), UNDEF(0x0), 'All I can do now is stick to the spriggan way.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.02699999511241913), UNDEF(0x0), FLOAT(1.5829997062683105), UNDEF(0x0), FLOAT(-0.8229999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.4149999618530273), UNDEF(0x0), FLOAT(158.32098388671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6940000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(4.153999328613281), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-3.496999740600586), UNDEF(0x0), FLOAT(1.2319998741149902), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39374), UNDEF(0x0), 'Listen to you, talking the talk.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39375), UNDEF(0x0), "Do allow us to assist when it comes time to 'walk the", UNDEF(0x0), INT(10), UNDEF(0x0), "walk,' as it were.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(-0.25899994373321533), UNDEF(0x0), FLOAT(1.6029996871948242), UNDEF(0x0), FLOAT(0.3370000123977661), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.894998550415039), UNDEF(0x0), FLOAT(1.5629997253417969), UNDEF(0x0), FLOAT(0.3370000123977661), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8919992446899414), UNDEF(0x0), FLOAT(-154.0379638671875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8609998226165771), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39376), UNDEF(0x0), "Yeah. 'Sides, this is Professor Hamilton we're dealin'", UNDEF(0x0), INT(10), UNDEF(0x0), "with. No way she doesn't have her reasons.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39377), UNDEF(0x0), 'But first, we need to meet with Agnès and', UNDEF(0x0), INT(10), UNDEF(0x0), 'Dominique and see what they know.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E[3333332[autoE2]]#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39378), UNDEF(0x0), 'No need to tell us twice!', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B[7]', UNDEF(0x0)],
    )

    add_struct(
	id = 53,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), '', UNDEF(0x0), FLOAT(0.085999995470047), UNDEF(0x0), FLOAT(1.5429997444152832), UNDEF(0x0), FLOAT(-0.19099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 55,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(2.5149993896484375), UNDEF(0x0), FLOAT(199.90399169921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1389999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 3,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvGyuSit', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_6#M_0#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39379), UNDEF(0x0), "You said it. This time, I'm gonna be the one grilling", UNDEF(0x0), INT(10), UNDEF(0x0), 'Grammy for a change!', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvSianSitEnd', UNDEF(0x0), INT(-1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[33333332[autoE2]]#M_A#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39380), UNDEF(0x0), "Bermotti's already on the case, so a lead is sure to", UNDEF(0x0), INT(10), UNDEF(0x0), 'follow soon.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.5), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_00_05

    CallFunction("EVENT_BEGIN", [INT(1005)])
    CallFunction("camera_lookat", [FLOAT(5.743999481201172), FLOAT(1.1999998092651367), FLOAT(-2.9679994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.796999931335449), FLOAT(-24.967994689941406), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.129999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("PTRT_LOAD", [INT(0), 'svis3_4_05'])
    CallFunction("PTRT_LOAD", [INT(1), 'svis3_4_03'])
    CallFunction("PTRT_LOAD", [INT(2), 'svis3_4_03_01'])
    CallFunction("PTRT_LOAD", [INT(3), 'svis3_4_03_02'])
    CallFunction("PTRT_LOAD", [INT(4), 'svis3_4_04'])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(134), '', '', INT(0)])
    CallFunction("chr_create", [INT(135), '', '', INT(0)])
    CallFunction("chr_create", [INT(188), '', '', INT(0)])
    CallFunction("chr_create", [INT(6100), '', '', INT(0)])
    CallFunction("chr_create", [INT(104), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("chr_create", [INT(40801), 'e09kmo90', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(40801), INT(0), INT(0)])
    CallFunction("chr_face", [INT(10), '#E[7]#M[2]#B_0'])
    CallFunction("chr_face", [INT(4), '#E[2]#M[E]#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_set_flag", [INT(10002), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(0), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(2), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(3), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(6), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(10), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(11), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(5), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(159), or1(or1(INT(4), INT(8)), INT(16))])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0)])
    Command("SetAnimation", [INT(10003), INT(2), 'AniRun', INT(0)])
    CallFunction("chr_set_flag", [INT(40801), or1(or1(INT(4), INT(8)), INT(16))])
    CallFunction("chr_set_flag", [INT(134), INT(2)])
    CallFunction("chr_set_flag", [INT(135), INT(2)])
    CallFunction("chr_set_flag", [INT(188), INT(2)])
    CallFunction("chr_set_flag", [INT(6100), INT(2)])
    CallFunction("chr_set_flag", [INT(104), INT(2)])
    CallFunction("MoveCar_L1100_Morning", [])
    CallFunction("MAPOBJ_DISABLE", ['tower'])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(159), INT(10002), 'Ride_Point2', 'AniSitWait', INT(0), FLOAT(-0.19999998807907104), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point3', 'AniSitWait', INT(0), FLOAT(-0.19999998807907104), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point4', 'AniSitWait', INT(0), FLOAT(-0.25), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(11), INT(10002), 'Ride_Point5', 'AniSitWait', INT(0), FLOAT(-0.25), INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point6', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point8', 'AniEv55020', FLOAT(-0.06999999284744263), INT(0), INT(0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(5), INT(10003), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_attach_chr", [INT(10002), 'Ride_Point4', INT(40801), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(0.0), FLOAT(0.5149998664855957), FLOAT(0.29600000381469727), FLOAT(180.0)])
    CallFunction("chr_look_dir", [INT(4), FLOAT(-15.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvKeyboardSit', INT(-1), FLOAT(1.0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvUdegumiFSitLoop', INT(-1), FLOAT(1.0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(7.153999328613281), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(3.601999282836914), FLOAT(0.0), FLOAT(-2.7139997482299805), FLOAT(1.2319998741149902)])
    CallFunction("chr_attach_load_model", [INT(10002), INT(0), 'e45lig00', INT(0)])
    CallFunction("chr_attach_obj", [INT(10002), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [INT(10002), INT(0), subtract(FLOAT(6.663000106811523), FLOAT(7.153999328613281)), FLOAT(1.9189996719360352), FLOAT(0.37099993228912354), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("chr_attach_play_animeclip", [INT(10002), INT(0), 'light_on', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_attach_load_model", [INT(10003), INT(0), 'e45lig00', INT(0)])
    CallFunction("chr_attach_obj", [INT(10003), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [INT(10003), INT(0), FLOAT(-0.25899994373321533), FLOAT(0.812999963760376), FLOAT(0.6940000057220459), INT(0), INT(0), INT(90), INT(1), INT(1), INT(1)])
    CallFunction("chr_attach_play_animeclip", [INT(10003), INT(0), 'light_on', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(159), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(2), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(3), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(6), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(4), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(10), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(11), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(0.13199996948242188), FLOAT(3.4369993209838867), FLOAT(-6.097999572753906), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.7209999561309814), FLOAT(-37.35899353027344), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.372997283935547), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.2869999408721924), FLOAT(1.6719999313354492), FLOAT(-5.342998504638672), INT(8), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(5.62299919128418), FLOAT(355.5469970703125), FLOAT(-0.0), INT(8), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(14.365997314453125), INT(6), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-4.0), FLOAT(-6.0), FLOAT(-60.0), INT(0)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-10.0), INT(1), FLOAT(0.0), FLOAT(1.0), INT(20), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(2.299999237060547)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(1), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_set_display_name", [INT(134), 'Jack'])
    Command("Cmd_text_06", [INT(134), '<#E_0#M_0#B_0>', INT(11), INT(39339), '<C8>Vamos pedir pro Giordano dar uma carona pra capital', INT(10), 'assim que a gente confirmar que aqueles Vestígios não', INT(10), 'deixaram nenhuma surpresa desagradável para trás.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(134), ''])
    CallFunction("chr_set_display_name", [INT(135), 'Halle'])
    Command("Cmd_text_06", [INT(135), '<#E_0#M_0#B_0>', INT(11), INT(39340), '<C8>A gente passa os detalhes pro Bermotti também, então', INT(10), 'foquem apenas em chegar até a Agnès, beleza?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(135), ''])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-1.4099998474121094), FLOAT(1.1999998092651367), FLOAT(-2.9679994583129883), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(3.796999931335449), FLOAT(335.031982421875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.129999160766602), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.7649998664855957), FLOAT(1.1999998092651367), FLOAT(-0.7819998264312744), INT(6), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(3.616999626159668), FLOAT(343.68994140625), FLOAT(-0.0), INT(6), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("sound_set_se_volume", [INT(40580), FLOAT(-7.0), INT(1)])
    CallFunction("sound_set_se_volume", [INT(40500), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(1), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_set_display_name", [INT(188), 'Leroy'])
    Command("Cmd_text_06", [INT(188), '<#E_0#M_0#B_0>', INT(11), INT(39341), '<C8>Eu pretendo pegar uma carona também, logo depois', INT(10), 'do meu checkup ao meio-dia.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(188), '<#E_0#M_0#B_0>', INT(11), INT(39342), '<C8>Qualquer coisa pra vazar antes que os cobradores', INT(10), 'sintam meu ch—digo, hã, pra dar uma', INT(10), 'mãozinha pra vocês!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(188), ''])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(1.36899995803833), FLOAT(1.5939998626708984), FLOAT(-1.2919998168945312), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(9.169998168945312), FLOAT(233.31195068359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3189997673034668), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.8650000095367432), FLOAT(1.5939998626708984), FLOAT(-0.16399997472763062), INT(6), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(6), '#E[1]#M[0]#B_0'])
    CallFunction("chr_look_dir", [INT(6), INT(-10), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_set_pos", [INT(3), INT(0), FLOAT(-0.25), INT(0), FLOAT(0.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [INT(2), FLOAT(0.04999999701976776), FLOAT(-0.19999998807907104), INT(0), FLOAT(0.0)])
    Command("SetAnimation", [INT(2), INT(2), 'AniSitWait', INT(-1), FLOAT(1.0), INT(0)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(2), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("wait", [FLOAT(1.6999998092651367)])
    CallFunction("sound_stop_se", [INT(40580), INT(1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_set_display_name", [INT(6100), 'Shannon'])
    Command("Cmd_text_06", [INT(6100), '<#E_0#M_0#B_0>', INT(11), INT(39343), '<C8>Hmm... Ainda não entendi direito, mas basicamente,', INT(10), 'vocês têm coisas importantes pra resolver em', INT(10), 'Edith, né?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6100), '<#E[5]#M_4#B_0>', INT(11), INT(39344), '<C8>Boa viagem! Vamos sair de novo na próxima vez que você', INT(10), 'estiver na área, Risette! ♪'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(6100), ''])
    Command("SetAnimation", [INT(10002), INT(2), 'AniWait', INT(0)])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.20800000429153442), FLOAT(1.4619998931884766), FLOAT(-1.4239997863769531), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(8.336997985839844), FLOAT(196.876953125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0399999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(-60.0), INT(1)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-4.0), FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(3), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("CHR_LOOK_RESET", [INT(6), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(6), '<#E_0#M[4]#B_0>', INT(11), INT(39345), '...'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(3), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvRyoteAtamaSit', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(3), INT(-5), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#E[1]#M_0#B_0>', INT(11), INT(39346), 'Heh... O que aquele bosta do meu pai faz não significa', INT(10), 'porra nenhuma pra mim.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_LOOK_RESET", [INT(3), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_0#B_0>', INT(11), INT(39347), 'Mas o Quebrador de Juramentos tirar o nariz de onde não', INT(10), 'foi chamado? Essa sim foi uma surpresa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_0#M_0#B_0>', INT(11), INT(39348), '...Sem dúvida.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("CHR_SHOW", [INT(11)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvUdegumiFSitEnd', INT(-1), FLOAT(1.0)])
    CallFunction("chr_set_display_name", [INT(104), 'Harwood, o Quebrador de Juramentos'])
    Command("Cmd_text_06", [INT(104), '<#E[1]#M_0#B_0>', INT(11), INT(39349), '<C8>Pois bem. Com o rosto por trás da máscara', INT(10), 'confirmado, é minha deixa pra picar a mula.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(104), '<#E_0#M_0#B_0>', INT(11), INT(39350), '<C8>Não encarem isso como a recompensa pelo 4SPG...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(0), INT(5), INT(40), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(104), '<#E_0#M_0#B_0>', INT(11), INT(39351), '<C8>...mas vou ficar de olho na área caso aquela', INT(10), 'escória tente alguma gracinha. Pelo menos por hoje.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_display_name", [INT(104), ''])
    CallFunction("camera_lookat", [FLOAT(6.576999664306641), FLOAT(1.565999984741211), FLOAT(0.4419999122619629), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(2.4200000762939453), FLOAT(-23.01799774169922), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1239995956420898), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(4), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_2#B_0>', INT(11), INT(39352), '<K>O cara deve ter umas pendências do emprego antigo na', INT(10), 'Ordem do Cavalo do Luar.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_NO", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B[3]>', INT(11), INT(39353), '<K>Enfim, parece que os outros Executores estão na', INT(10), 'espreita, então deixa eles brincarem de sentinela por enquanto.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.60099983215332), FLOAT(1.5969996452331543), FLOAT(0.19900000095367432), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.663999557495117), FLOAT(1.6599998474121094), FLOAT(1.1059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.69999694824219), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', INT(11), INT(39354), 'Falando nisso, é uma pequena surpresa você ter decidido', INT(10), 'vir com a gente.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(0), '#E_0#M_0#B[3]'])
    CallFunction("chr_look_roll", [INT(0), INT(5), FLOAT(0.5999999046325684)])
    CallFunction("wait", [FLOAT(0.3999999761581421)])
    CallFunction("camera_lookat", [FLOAT(7.361000061035156), FLOAT(1.4719996452331543), FLOAT(0.5239999294281006), FLOAT(1.6999998092651367), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.563999176025391), FLOAT(1.6349997520446777), FLOAT(0.9789998531341553), FLOAT(1.6999998092651367), INT(3), INT(-1)])
    CallFunction("camera_wait", [INT(65535), INT(-1)])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(159), '<#E_0#M_0#B_0>', INT(11), INT(39355), 'Nem tanto. Tenho certeza de que o Ixs já fugiu da cidade', INT(10), 'de qualquer jeito.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.5839996337890625), FLOAT(1.5159997940063477), FLOAT(0.6289999485015869), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.015998840332031), FLOAT(166.16497802734375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.681999921798706), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(31.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_reset", [INT(159), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(159), INT(2), 'AniEvHookakiSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(159), '<#E[1]#M_0#B_0>', INT(11), INT(39356), 'Além disso, você se esforçou muito no meu pedido.', INT(10), 'Tenho que te compensar de ALGUMA forma.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B[3]>', INT(11), INT(39357), '<K>É? Nesse caso, quanto mais gente, melhor.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10002), INT(2), 'AniWait', INT(0)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(7.302999496459961), FLOAT(1.429999828338623), FLOAT(-0.6729998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.4589996337890625), FLOAT(-150.1719970703125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.2319998741149902), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.19999694824219), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(159), '#E_0#M_0#B_0'])
    CallFunction("sound_play_se", [INT(42000), FLOAT(-10.0), FLOAT(0.19999998807907104), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvSianSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_A#B_0>', INT(11), INT(39358), 'Uma garota de integridade no fim das contas, vejo.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(2), INT(159), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGyuRyoteSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_0#B_0>', INT(11), INT(39359), 'A gente fica feliz em ter poder de fogo extra também!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(4), '<#E[3333331]#M_A#B_0>', INT(11), INT(39360), 'Com certeza. Agora, chegar até a Agnès e a Renne', INT(10), 'é prioridade.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_ERASE", [INT(11)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.10999998450279236), FLOAT(1.4829998016357422), FLOAT(-0.13799995183944702), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(6.052999496459961), FLOAT(308.39990234375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0399999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(159), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvRyoteAtamaSitEnd', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_dir", [INT(4), FLOAT(0.0), FLOAT(0.0), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvKeyboardSitKeep', FLOAT(-1.0), FLOAT(1.0)])
    CallFunction("sound_stop_se", [INT(42000), FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(4), '<#E[9]#M_0#B_0>', INT(11), INT(39361), 'Mas tenho más notícias: os Xiphas das duas estão', INT(10), 'totalmente isolados da rede.'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvUdegumiSit', INT(-1), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_0#B_0>', INT(11), INT(39362), 'A única explicação que me ocorre é que', INT(10), 'elas estão em algum tipo de ambiente especial que', INT(10), 'bloqueia o sinal.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(0), INT(-5), INT(30), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_2#B[3]>', INT(11), INT(39363), '<K>Imaginei...'])
    CallFunction("wait_prompt", [])
    Command("SetAnimation", [INT(10002), INT(2), 'AniWait', INT(0)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.16399997472763062), FLOAT(1.4829998016357422), FLOAT(-0.4169999361038208), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(6.224998474121094), FLOAT(211.490966796875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0399999618530273), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_SHOW", [INT(11)])
    CallFunction("chr_look_chr", [INT(10), INT(4), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', INT(11), INT(39364), 'É a mesma coisa com a Vovó. Mas tirando isso, Quatre...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(3), INT(4), FLOAT(0.2999999523162842)])
    Command("SetAnimation", [INT(3), INT(2), 'AniEvUdegumiSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', INT(11), INT(39365), 'Você tá segurando a onda em relação à sua avó?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(3.601999282836914), FLOAT(0.0), FLOAT(-4.079999923706055), FLOAT(1.2319998741149902)])
    CallFunction("camera_lookat", [FLOAT(7.140998840332031), FLOAT(1.4649996757507324), FLOAT(-0.3049999475479126), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.862998962402344), FLOAT(158.81195068359375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.750999927520752), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("SetAnimation", [INT(2), INT(2), 'AniEvGyuRyoteSitEnd', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_2#M_0#B[7]'])
    CallFunction("chr_look_chr", [INT(5), INT(4), FLOAT(0.2999999523162842)])
    CallFunction("CHR_LOOK_RESET", [INT(4), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(4), INT(-5), INT(-30), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_roll", [INT(4), INT(-5), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(4), '<#E[9]#M_A#B_0>', INT(11), INT(39366), 'Estou... Descobrir que o Kevin estava atrás dela esse tempo', INT(10), 'todo foi um choque, obviamente...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_dir", [INT(4), INT(-15), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_roll", [INT(4), INT(0), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvTemuneSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(4), '<#E[33332[autoE2]]#M_0#B_0>', INT(11), INT(39367), 'Mas ela tem muitos aliados... E meu instinto diz', INT(10), 'que o Swin e os outros estão tramando algo.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(4), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(4), '<#E[9999998[autoE8]]#M_A#B[003]>', INT(11), INT(39368), 'Dito isso... Não concordo exatamente com', INT(10), 'todo mundo que está do lado dela.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(-6.0), FLOAT(-60.0), INT(1)])
    CallFunction("PTRT_SHOW", [INT(0), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(2.299999237060547)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.5319998264312744), FLOAT(1.5229997634887695), FLOAT(-1.2609996795654297), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(4.219999313354492), FLOAT(210.89300537109375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0039997100830078), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(4), FLOAT(0.5999999046325684)])
    CallFunction("chr_move_to", [INT(10003), FLOAT(3.989999771118164), FLOAT(0.0), FLOAT(-4.079999923706055), FLOAT(0.04999999701976776), FLOAT(0.0), INT(64)])
    CallFunctionFromAnotherScript("sound", "PortraitSound", [FLOAT(0.0), FLOAT(0.0), INT(1)])
    CallFunction("PTRT_ERASE", [INT(0), FLOAT(1.0)])
    CallFunction("wait", [FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(2), INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0>', INT(11), INT(39369), 'Quatre...'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(5), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("Cmd_text_06", [INT(5), '<#E[3333332[autoE2]]#M_2#B_0>', INT(11), INT(39370), '<C1>Os detalhes nos escapam. Isto é, até você poder perguntar', INT(10), 'diretamente.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("chr_stop_move", [INT(10003), INT(0)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(5.227998733520508), FLOAT(0.0), FLOAT(-4.079999923706055), FLOAT(1.2319998741149902)])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.09099999070167542), FLOAT(1.5029997825622559), FLOAT(-0.4799998998641968), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(0.623999834060669), FLOAT(182.40399169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7969999313354492), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_dir", [INT(0), INT(10), INT(60), FLOAT(0.2999999523162842)])
    CallFunction("chr_look_dir", [INT(3), INT(-10), INT(0), FLOAT(0.5999999046325684)])
    CallFunction("chr_look_dir", [INT(4), INT(0), INT(-40), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvTemuneSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_A#B_0>', INT(11), INT(39371), 'Penso exatamente a mesma coisa.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E[1]#M_A#B_0>', INT(11), INT(39372), 'Tenho um palpite de que vamos conseguir fazer contato', INT(10), 'depois do lançamento, de um jeito ou de outro.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat", [FLOAT(7.112998962402344), FLOAT(1.5029997825622559), FLOAT(-0.4789999723434448), INT(4), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(1.1529998779296875), FLOAT(173.7769775390625), FLOAT(-0.0), INT(4), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(4), FLOAT(0.5999999046325684)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvPhoneSousaSit', INT(-1), FLOAT(1.0)])
    CallFunction("chr_face", [INT(3), '#E[1]#M_0#B_0'])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_A#B_0>', INT(11), INT(39373), 'O Yang e a Essy devem estar prontos pra agir também...', INT(10), 'O que me resta é seguir o estilo spriggan de ser.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.02699999511241913), FLOAT(1.5829997062683105), FLOAT(-0.8229999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(2.4149999618530273), FLOAT(158.32098388671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.6940000057220459), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(4.153999328613281), FLOAT(0.0), FLOAT(-3.496999740600586), FLOAT(1.2319998741149902)])
    CallFunction("CHR_LOOK_RESET", [INT(5), FLOAT(0.5999999046325684)])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("CHR_LOOK_RESET", [INT(3), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_0#B_0>', INT(11), INT(39374), 'Olha só você, cheio de marra.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(6), INT(4), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_0#B_0>', INT(11), INT(39375), 'Mas permita que a gente ajude na hora de', INT(10), 'colocar a mão na massa, por assim dizer.'])
    CallFunction("wait_prompt", [])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(-0.25899994373321533), FLOAT(1.6029996871948242), FLOAT(0.3370000123977661), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.894998550415039), FLOAT(1.5629997253417969), FLOAT(0.3370000123977661), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8919992446899414), FLOAT(-154.0379638671875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8609998226165771), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(0), FLOAT(0.5999999046325684)])
    Command("Cmd_text_06", [INT(0), '<#E[1]#M_0#B_0>', INT(11), INT(39376), 'É. Além disso, a gente tá lidando com a Professora Hamilton.', INT(10), 'Duvido que ela não tenha seus motivos.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', INT(11), INT(39377), 'Mas antes, precisamos encontrar a Agnès e a', INT(10), 'Dominique pra ver o que elas sabem.'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(2), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(2), '<#E[3333332[autoE2]]#M_0#B_0>', INT(11), INT(39378), 'Não precisa nem pedir!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_ERASE", [INT(159)])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B[7]'])
    CallFunction("camera_lookat_chr", [INT(10002), '', FLOAT(0.085999995470047), FLOAT(1.5429997444152832), FLOAT(-0.19099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate_chr", [INT(10002), FLOAT(2.5149993896484375), FLOAT(199.90399169921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1389999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("CHR_LOOK_RESET", [INT(10), FLOAT(0.3999999761581421)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvGyuSit', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(10), '<#E_6#M_0#B_0>', INT(11), INT(39379), 'Falou e disse. Dessa vez, sou eu quem vai interrogar', INT(10), 'a Vovó pra variar!'])
    CallFunction("wait_prompt", [])
    CallFunction("CHR_HEAD_YES", [INT(11), FLOAT(1.0), FLOAT(1.0), FLOAT(0.0), FLOAT(0.0)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEvSianSitEnd', INT(-1), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(11), '<#E[33333332[autoE2]]#M_A#B_0>', INT(11), INT(39380), 'O Bermotti já está no caso, então logo logo', INT(10), 'aparece uma pista.'])
    CallFunction("wait_prompt", [])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [FLOAT(3.5)])
    CallFunction("CHR_SHOW", [INT(159)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2712b
    set_current_function("EV_04_00_05_END")
    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EyecatchSoundStop', UNDEF(0x0)],
    )

    add_struct(
	id = 93,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 109,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), 'vis3_4080', UNDEF(0x0)],
    )

    add_struct(
	id = 112,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 114,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 111,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 110,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0)],
    )

    add_struct(
	id = 47,
	nb_sth1 = 0x0,
	array2 = [INT(5034), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 106,
	nb_sth1 = 0x0,
	array2 = ['insa_11', UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 107,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_00_05_END

    CallFunctionFromAnotherScript("sound", "EyecatchSoundStop", [])
    CallFunction("event_reset_allskip", [])
    CallFunction("portrait_create", [INT(30), 'vis3_4080', INT(-1), INT(-1), INT(-1), INT(-1), INT(0)])
    CallFunction("portrait_set_pos", [INT(30), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("portrait_show", [INT(30)])
    CallFunction("portrait_set_alpha", [INT(30), FLOAT(1.0), FLOAT(0.0), INT(0)])
    CallFunction("fade_in", [FLOAT(2.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(5)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("portrait_release", [INT(30)])
    CallFunction("SOUND_PLAY_BGM", [INT(5034), FLOAT(0.5), INT(0), INT(0), INT(0), INT(0), INT(244)])
    CallFunction("movie_play", ['insa_11', INT(0), INT(0)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("movie_wait", [INT(0)])
    CallFunction("fade_out", [FLOAT(0.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x27383
    set_current_function("EV_04_01_00")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(1006), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.897998809814453), UNDEF(0x0), FLOAT(1.7619996070861816), UNDEF(0x0), FLOAT(1.804999828338623), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(15.064998626708984), UNDEF(0x0), FLOAT(1.1519999504089355), UNDEF(0x0), FLOAT(-6.638999938964844), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 48,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 91,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0)],
    )

    add_struct(
	id = 92,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0)],
    )

    add_struct(
	id = 63,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), 'chr0006_c05', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 41,
	nb_sth1 = 0x0,
	array2 = ['#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 40,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40870), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(40871), UNDEF(0x0)],
    )

    add_struct(
	id = 35,
	nb_sth1 = 0x0,
	array2 = ['tower', UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'Spine1', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'Spine2', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'Spine1', UNDEF(0x0), INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'Spine2', UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'RightForeArm', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'Spine1', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'Spine2', UNDEF(0x0)],
    )

    add_struct(
	id = 65,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'RightForeArm', UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10002), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10003), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point1', UNDEF(0x0), 'AniEv55010', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point2', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point3', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point4', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point5', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point6', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point7', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 5,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10002), UNDEF(0x0), 'Ride_Point8', UNDEF(0x0), 'AniEv55020', UNDEF(0x0)],
    )

    add_struct(
	id = 4,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(10003), UNDEF(0x0), 'Ride_Point', UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(7.153999328613281), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), FLOAT(4.0989990234375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(-0.48399996757507324), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(4), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 84,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(1.299999713897705), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), FLOAT(4.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(100.0), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 77,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0), FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 94,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 101,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.404998779296875), UNDEF(0x0), FLOAT(0.9429998397827148), UNDEF(0x0), FLOAT(0.4869999885559082), UNDEF(0x0), INT(4), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(4), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookSitLoop', UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-10.0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(1200), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'July 12th, 11:00AM', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40500), UNDEF(0x0), FLOAT(-3.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.533998489379883), UNDEF(0x0), FLOAT(1.4519996643066406), UNDEF(0x0), FLOAT(-0.20899999141693115), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.981998443603516), UNDEF(0x0), FLOAT(-100.18698120117188), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.8919992446899414), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.6649999618530273), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 76,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 103,
	nb_sth1 = 0x0,
	array2 = [INT(1000), UNDEF(0x0), INT(800), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(13), UNDEF(0x0), INT(500), UNDEF(0x0), 'Autobahn - Northeastern Route', UNDEF(0x0), INT(10), UNDEF(0x0), '150 selge north of Edith', UNDEF(0x0)],
    )

    add_struct(
	id = 102,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 122,
	nb_sth1 = 0x0,
	array2 = [INT(40580), UNDEF(0x0), FLOAT(-60.0), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.EvCarRunSe', UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0), FLOAT(-20.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 7,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.14900016784668), UNDEF(0x0), FLOAT(1.496999740600586), UNDEF(0x0), FLOAT(-0.12399998307228088), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.461999893188477), UNDEF(0x0), FLOAT(-24.746994018554688), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0439996719360352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.189998626708984), UNDEF(0x0), FLOAT(1.497999668121338), UNDEF(0x0), FLOAT(-0.10400000214576721), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 86,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(-0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 83,
	nb_sth1 = 0x0,
	array2 = [INT(10002), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(123), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(123), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39381), UNDEF(0x0), '<C1>Jack and Halle caught me up a bit ago. Sounds like', UNDEF(0x0), INT(10), UNDEF(0x0), 'things have gone upside-down and sideways.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(123), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39382), UNDEF(0x0), '<C1>That aside, I was able to pinpoint the limousine that', UNDEF(0x0), INT(10), UNDEF(0x0), 'picked up Agnès and company late last night.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(123), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39383), UNDEF(0x0), '<C1>They seem to have made their way into the', UNDEF(0x0), INT(10), UNDEF(0x0), 'Presidential Office in the Vantail District, but there', UNDEF(0x0), INT(10), UNDEF(0x0), "hasn't been any other movement since.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.104999542236328), UNDEF(0x0), FLOAT(1.4449996948242188), UNDEF(0x0), FLOAT(-0.48299992084503174), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.708000183105469), UNDEF(0x0), FLOAT(164.8389892578125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.6449999809265137), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(33.19999694824219), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), 'I see... Though we were already aware that Agnès was', UNDEF(0x0), INT(10), UNDEF(0x0), 'intended to spend the night there.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[32[autoE2]]#M_2#B[03]>', UNDEF(0x0), 'Yeah. René told us as much.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.3999999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Still, it'd be odd for Renne and Dominique to stay,", UNDEF(0x0), INT(10), UNDEF(0x0), "too, wouldn't it?", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "There's also the fact that we can't get ahold of either", UNDEF(0x0), INT(10), UNDEF(0x0), 'of them.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.754999160766602), UNDEF(0x0), FLOAT(1.4819998741149902), UNDEF(0x0), FLOAT(-0.9029998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.147998809814453), UNDEF(0x0), FLOAT(170.0789794921875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1399998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "I hate to suggest it, but... Is it maybe possible they're", UNDEF(0x0), INT(10), UNDEF(0x0), 'all being kept under house arrest?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "That's a safe bet... Especially when the Presidential", UNDEF(0x0), INT(10), UNDEF(0x0), 'Office has a classified manhunt out on the professor.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#L_0#G[5]#M_2#B_0>', UNDEF(0x0), '<K><C1>Dominique is indeed a cohort of hers, whereas Agnès', UNDEF(0x0), INT(10), UNDEF(0x0), "may be collaborating in some way we've yet to", UNDEF(0x0), INT(10), UNDEF(0x0), 'fathom...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.281000137329102), UNDEF(0x0), FLOAT(1.4699997901916504), UNDEF(0x0), FLOAT(-1.5999999046325684), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-2.171999931335449), UNDEF(0x0), FLOAT(-139.0009765625), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.060999870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "Then on the flip side, Renne's only being held captive", UNDEF(0x0), INT(10), UNDEF(0x0), 'because she got caught in the crossfire...right?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), 'That is a distinct possibility, yes. It may be that they', UNDEF(0x0), INT(10), UNDEF(0x0), 'are sequestered in separate parts of the Presidential', UNDEF(0x0), INT(10), UNDEF(0x0), 'Office, among other alternatives...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.454999923706055), UNDEF(0x0), FLOAT(1.4730000495910645), UNDEF(0x0), FLOAT(0.15099996328353882), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.187999725341797), UNDEF(0x0), FLOAT(168.958984375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0850000381469727), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "At any rate, they're probably in rooms with all devices", UNDEF(0x0), INT(10), UNDEF(0x0), 'removed and zero network connections.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "This is No. XV we're talking about: the legendary", UNDEF(0x0), INT(10), UNDEF(0x0), "Kitty. If she's been declawed, then that says it all.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), "Young Man's Voice", UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#L_7#G[4]#M_6#B_0#S_1>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39384), UNDEF(0x0), "<S5><C1>Sweet Aidios almighty! It's just been one", UNDEF(0x0), INT(10), UNDEF(0x0), 'bombshell after another this entire call!', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 78,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.189998626708984), UNDEF(0x0), FLOAT(1.5339999198913574), UNDEF(0x0), FLOAT(-0.08100000023841858), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 50,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.697999954223633), UNDEF(0x0), FLOAT(1.6479997634887695), UNDEF(0x0), FLOAT(-0.8839998245239258), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.227998733520508), UNDEF(0x0), FLOAT(1.5049996376037598), UNDEF(0x0), FLOAT(-0.10599997639656067), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(123), UNDEF(0x0), '#E_8#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(123), UNDEF(0x0), INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E[9]#M_2#B_0#S_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39385), UNDEF(0x0), '<C1>When Inspector Daswani reported the Anchorville', UNDEF(0x0), INT(10), UNDEF(0x0), 'case as more or less closed, I figured that was that...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39386), UNDEF(0x0), '<C1>But then he ordered me to work together with you,', UNDEF(0x0), INT(10), UNDEF(0x0), 'and NOW here I am patching into some confidential', UNDEF(0x0), INT(10), UNDEF(0x0), 'secrets share-a-thon!', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 56,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.9720001220703125), UNDEF(0x0), FLOAT(1.4739999771118164), UNDEF(0x0), FLOAT(-0.23899996280670166), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.930999755859375), UNDEF(0x0), FLOAT(167.8299560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.363999843597412), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.09999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[98[autoE8]]#M_0#B[3]>', UNDEF(0x0), "Sorry 'bout that, Nate. Still willin' to throw us a bone,", UNDEF(0x0), INT(10), UNDEF(0x0), 'though?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[10[autoE0]]#M_0#B_0>', UNDEF(0x0), "After all, we've got a part-timer and some associates", UNDEF(0x0), INT(10), UNDEF(0x0), "who're likely being illegally detained.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.674999237060547), UNDEF(0x0), FLOAT(1.5759997367858887), UNDEF(0x0), FLOAT(0.5239999294281006), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.5490000247955322), UNDEF(0x0), FLOAT(-104.97000122070312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9800000190734863), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "And up against us ain't just any CID analyst—it's", UNDEF(0x0), INT(10), UNDEF(0x0), "René Kincaid, the president's aide and the sword at", UNDEF(0x0), INT(10), UNDEF(0x0), 'his side.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B[3]>', UNDEF(0x0), 'Best to have every card we can play up our sleeves, be', UNDEF(0x0), INT(10), UNDEF(0x0), 'they bracers, informants...or even the fuzz.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E_8#M[2]#B_0><KR>', UNDEF(0x0), '<C1>Ggh...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.327999114990234), UNDEF(0x0), FLOAT(1.4639997482299805), UNDEF(0x0), FLOAT(-0.7559998035430908), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.410999298095703), UNDEF(0x0), FLOAT(-143.3299560546875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.13100004196167), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Van...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E[3]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.1499999761581421), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(2), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Please, Detective? We'd really appreciate it.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.1829986572265625), UNDEF(0x0), FLOAT(1.5089998245239258), UNDEF(0x0), FLOAT(-0.09999999403953552), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.050998687744141), UNDEF(0x0), FLOAT(-26.209999084472656), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7819998264312744), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.875), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 70,
	nb_sth1 = 0x0,
	array2 = [INT(6), UNDEF(0x0), FLOAT(7.191999435424805), UNDEF(0x0), FLOAT(1.5359997749328613), UNDEF(0x0), FLOAT(-0.10899999737739563), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), "<C1>*sigh* Fine, fine... Only because it's Agnès, though!", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E_8#M_2#B[3]>', UNDEF(0x0), "<C1>I mean, sure, this is the first I've ever heard about her", UNDEF(0x0), INT(10), UNDEF(0x0), "being President Gramheart's kid...", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E[32[autoE2]]#M_2#B_0>', UNDEF(0x0), '<C1>But at the end of the day, she and the rest of you have', UNDEF(0x0), INT(10), UNDEF(0x0), 'had our backs who knows how many times now.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_0#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), '<KR>Heh... Glad to hear it.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.049999237060547), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(-1.0139999389648438), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.2509994506835938), UNDEF(0x0), FLOAT(-159.52996826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5709996223449707), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_J#M_0#B_0>', UNDEF(0x0), 'This is your chance to earn some macho cred—maybe', UNDEF(0x0), INT(10), UNDEF(0x0), 'relight that spark between you and your girl.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E[98[autoE8]]#M_A#B[03]', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E[I]#M_6#B_0><K>', UNDEF(0x0), "<C1>Hey, who asked you?! And we're plenty", UNDEF(0x0), INT(10), UNDEF(0x0), 'head-over-heels for each other already, thank you', UNDEF(0x0), INT(10), UNDEF(0x0), 'very much!', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.166999816894531), UNDEF(0x0), FLOAT(1.5069999694824219), UNDEF(0x0), FLOAT(-0.10599997639656067), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(9.451000213623047), UNDEF(0x0), FLOAT(-54.56999206542969), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8869998455047607), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.9709997177124023), UNDEF(0x0), FLOAT(-67.97000122070312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39387), UNDEF(0x0), "<C1>To be honest, I'm with the inspector on this one:", UNDEF(0x0), INT(10), UNDEF(0x0), "the CID's gone way out of line.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E[9]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39388), UNDEF(0x0), "<C1>They've been keeping this whole ulterior motive", UNDEF(0x0), INT(10), UNDEF(0x0), 'behind the space program under wraps from not only', UNDEF(0x0), INT(10), UNDEF(0x0), 'the public, but regular law enforcement, too.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39389), UNDEF(0x0), '<C1>And putting civilians under lock and key just tops it', UNDEF(0x0), INT(10), UNDEF(0x0), "all off, even IF one of them's the president's", UNDEF(0x0), INT(10), UNDEF(0x0), 'daughter...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.0839996337890625), UNDEF(0x0), FLOAT(1.4699997901916504), UNDEF(0x0), FLOAT(-0.1419999599456787), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.130996704101562), UNDEF(0x0), FLOAT(161.90997314453125), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.3129997253417969), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#E[32[autoE2]]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39390), UNDEF(0x0), "<C1>That's enough excuse to help out a bit until the", UNDEF(0x0), INT(10), UNDEF(0x0), 'inspector can make it back.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(118), UNDEF(0x0), '<#L_7#G[4]#M_2#B_0>', UNDEF(0x0), INT(11), UNDEF(0x0), INT(39391), UNDEF(0x0), '<C1>B-But only within the bounds of the law, got it?!', UNDEF(0x0), INT(10), UNDEF(0x0), "I'm not looking to lose my badge here!", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_0#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[98[autoE8]]#M_0#B[03]>', UNDEF(0x0), 'Yeah, yeah, we hear you. Seriously, though. This', UNDEF(0x0), INT(10), UNDEF(0x0), 'makes a real difference.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.181999206542969), UNDEF(0x0), FLOAT(1.488999843597412), UNDEF(0x0), FLOAT(-0.08699998259544373), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-0.22899997234344482), UNDEF(0x0), FLOAT(-70.97000122070312), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7730000019073486), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.170999526977539), UNDEF(0x0), FLOAT(1.4879999160766602), UNDEF(0x0), FLOAT(-0.1199999749660492), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#E_8#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 127,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(123), UNDEF(0x0), INT(118), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(123), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "<C1>Heehee. Well, now that that's settled, we might want", UNDEF(0x0), INT(10), UNDEF(0x0), 'to arrange a little meetup.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(118), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(123), UNDEF(0x0), '<#E[1]#M_0#B_0>', UNDEF(0x0), '<C1>Which reminds me: Renne may have been a no-go,', UNDEF(0x0), INT(10), UNDEF(0x0), 'but I did happen to get in touch with her fellow', UNDEF(0x0), INT(10), UNDEF(0x0), 'Student Council members.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(123), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), "<C1>Apparently, they've been mounting their own", UNDEF(0x0), INT(10), UNDEF(0x0), 'search... Mind if I extend the invite to them, since', UNDEF(0x0), INT(10), UNDEF(0x0), "you're in the same boat?", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_2#M_0#B_0>', UNDEF(0x0), '<K>Always the bridge over troubled waters. Go for it.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 126,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.831998825073242), UNDEF(0x0), FLOAT(1.4609999656677246), UNDEF(0x0), FLOAT(-0.5389997959136963), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.730998992919922), UNDEF(0x0), FLOAT(-123.32998657226562), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.119999885559082), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(2), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(4), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "I guess it's only natural that Albert and Odette would", UNDEF(0x0), INT(10), UNDEF(0x0), 'be worried sick.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(4), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.19999998807907104), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L_0#G[2]#M_0#B_0>', UNDEF(0x0), "Renne's really toughened them up, though, hasn't", UNDEF(0x0), INT(10), UNDEF(0x0), 'she? Having them on our side should let us breathe', UNDEF(0x0), INT(10), UNDEF(0x0), 'easier.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#L[#70s10[autoL0]]#G[2]#M_2#B[3]>', UNDEF(0x0), "Oh, and while we're at it, why don't I call up Rixia", UNDEF(0x0), INT(10), UNDEF(0x0), 'and Nina, too?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "<K>Eh... I wouldn't recommend that.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.68699836730957), UNDEF(0x0), FLOAT(1.5079998970031738), UNDEF(0x0), FLOAT(0.0029999995604157448), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.451000213623047), UNDEF(0x0), FLOAT(-157.52996826171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0729999542236328), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E[#70s98]#M[2]#B_0>', UNDEF(0x0), "Huh?<w600> Oh, yeah. Rixia's busy with Heiyue stuff,", UNDEF(0x0), INT(10), UNDEF(0x0), "isn't she?", UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 71,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'Spine1', UNDEF(0x0), INT(15), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'Spine2', UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(10), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEvPhoneLookSit', UNDEF(0x0), INT(-1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 81,
	nb_sth1 = 0x0,
	array2 = [INT(10), UNDEF(0x0), 'RightForeArm', UNDEF(0x0), INT(-10), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(10), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), "As for Nina... Umm... I don't think La Revue's", UNDEF(0x0), INT(10), UNDEF(0x0), 'playing today...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.215000152587891), UNDEF(0x0), FLOAT(1.4730000495910645), UNDEF(0x0), FLOAT(-1.1619997024536133), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.890998840332031), UNDEF(0x0), FLOAT(-171.3699951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.305999755859375), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.099998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.4119997024536133), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(123), UNDEF(0x0), '<#E_2#M_2#B_0><K>', UNDEF(0x0), '<C1>Speaking of Heiyue, about that intel on them and', UNDEF(0x0), INT(10), UNDEF(0x0), 'Marduk we discussed...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(3), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), "Right. Old Man Gien's another story, but I can", UNDEF(0x0), INT(10), UNDEF(0x0), 'probably get a bead on Ashen.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(6), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), "Incidentally, Mirabel arrived at the capital's garrison", UNDEF(0x0), INT(10), UNDEF(0x0), "approximately two hours earlier on our company's", UNDEF(0x0), INT(10), UNDEF(0x0), 'high-speed airship...', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.477998733520508), UNDEF(0x0), FLOAT(1.4829998016357422), UNDEF(0x0), FLOAT(0.3859999179840088), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.01099967956543), UNDEF(0x0), FLOAT(176.3499755859375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5209999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5979998111724854), UNDEF(0x0), INT(5), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.5), UNDEF(0x0), FLOAT(0.2999999523162842), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.299999713897705), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E[1]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.6999998092651367), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.048999786376953), UNDEF(0x0), FLOAT(1.4930000305175781), UNDEF(0x0), FLOAT(0.4649999141693115), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.6710000038146973), UNDEF(0x0), FLOAT(-99.55697631835938), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0439996719360352), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_0#M_0#B_0><KR>', UNDEF(0x0), '(By Nina, she means Nina Fenly, right? The one who', UNDEF(0x0), INT(10), UNDEF(0x0), 'revealed herself to be some special saint?)', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(159), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s32[autoE2]]#M_2#B[3]>', UNDEF(0x0), '(Already in the loop, huh...? But, yeah. Ten to one', UNDEF(0x0), INT(10), UNDEF(0x0), "says she's on the move over on that end.)", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.920999526977539), UNDEF(0x0), FLOAT(1.5229997634887695), UNDEF(0x0), FLOAT(0.5019998550415039), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7689998149871826), UNDEF(0x0), FLOAT(-16.156997680664062), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1729998588562012), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(31.699996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 0,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), INT(11), UNDEF(0x0), INT(2), UNDEF(0x0), 'AniEv55255', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5999999046325684), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 120,
	nb_sth1 = 0x0,
	array2 = [INT(41040), UNDEF(0x0), FLOAT(-6.0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_2#M_2#B[3]>', UNDEF(0x0), '<K>(All guild members A-rank and above have been', UNDEF(0x0), INT(10), UNDEF(0x0), 'notified, by the way.)', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(11), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 82,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), '#L_0#G[2]#M_2#B[3]', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#L_0#G[2]#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 11,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.256999969482422), UNDEF(0x0), FLOAT(1.494999885559082), UNDEF(0x0), FLOAT(0.20800000429153442), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.451000213623047), UNDEF(0x0), FLOAT(131.26995849609375), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.1059999465942383), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(34.59999084472656), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.288999557495117), UNDEF(0x0), FLOAT(1.496999740600586), UNDEF(0x0), FLOAT(0.24299997091293335), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 6,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(10003), UNDEF(0x0), INT(16), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_0#M_0#B_0>', UNDEF(0x0), 'Or so I was told by Guildmaster Evans when he', UNDEF(0x0), INT(10), UNDEF(0x0), 'arrived to assist the Edith branch last night.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'Evans... That guy people say is crazy strong?', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.420000076293945), UNDEF(0x0), FLOAT(1.5489997863769531), UNDEF(0x0), FLOAT(0.5059998035430908), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.8909997940063477), UNDEF(0x0), FLOAT(-119.64999389648438), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.9539999961853027), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(10.0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_0#M_2#B_0>', UNDEF(0x0), '<C1>Ah, yes. The eminent S-rank bracer who binds the', UNDEF(0x0), INT(10), UNDEF(0x0), "guild's Leman headquarters and cross-continental", UNDEF(0x0), INT(10), UNDEF(0x0), 'branches together.', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(5), UNDEF(0x0), '<#E_2#M_2#B_0>', UNDEF(0x0), '<C1>Doubtless he is a remarkable individual indeed, being', UNDEF(0x0), INT(10), UNDEF(0x0), "Cassius' senior.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s32[autoE2]]#M_2#B[7]>', UNDEF(0x0), "Must be, if even you're talkin' him up, Master... Not", UNDEF(0x0), INT(10), UNDEF(0x0), "that I haven't heard a few rumors myself.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s98[autoE8]]#M_0#B_0>', UNDEF(0x0), 'Man, could we use an old hand like that in our', UNDEF(0x0), INT(10), UNDEF(0x0), "corner. Guy's basically a walking gamebreaker.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.94999885559082), UNDEF(0x0), FLOAT(1.5269999504089355), UNDEF(0x0), FLOAT(0.312999963760376), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(11.570999145507812), UNDEF(0x0), FLOAT(144.54998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.870999813079834), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(27.199996948242188), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(2.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E_8#M_2#B_0>', UNDEF(0x0), 'That might prove difficult... As dependable as he is,', UNDEF(0x0), INT(10), UNDEF(0x0), "there's quite a lot resting on his shoulders.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(11), UNDEF(0x0), '<#E[3]#M_2#B_0>', UNDEF(0x0), "One in his position can't directly oppose the", UNDEF(0x0), INT(10), UNDEF(0x0), 'presidential administration. Hence why Zin and I are', UNDEF(0x0), INT(10), UNDEF(0x0), 'at your service.', UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(11), UNDEF(0x0), '#E_2#M_A#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(0), UNDEF(0x0), '<#E[#70s32[autoE2]]#M_0#B[03]>', UNDEF(0x0), 'Heh... The both of us, facing off with René? You', UNDEF(0x0), INT(10), UNDEF(0x0), "better believe I'll jump at that.", UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(7.569999694824219), UNDEF(0x0), FLOAT(1.495999813079834), UNDEF(0x0), FLOAT(0.37599992752075195), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(8.530998229980469), UNDEF(0x0), FLOAT(146.54998779296875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.7239999771118164), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(20.599998474121094), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.8339998722076416), UNDEF(0x0), INT(20), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 8,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), '#E[#70s98[autoE8]]#M_0#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 68,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(0.5), UNDEF(0x0)],
    )

    add_struct(
	id = 9,
	nb_sth1 = 0x0,
	array2 = [INT(159), UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(-0.0299999937415123), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(6), UNDEF(0x0), INT(159), UNDEF(0x0), '<#E_8#M[0]#B_0>', UNDEF(0x0), "(Just what's going on between these two? They", UNDEF(0x0), INT(10), UNDEF(0x0), 'seemed awful chummy back at Nemeth Island, too...)', UNDEF(0x0)],
    )

    add_struct(
	id = 129,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 105,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 123,
	nb_sth1 = 0x0,
	array2 = [INT(4), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x1,
	array2 = ['sound.StopEnvSe', UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 96,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 97,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 14,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_01_00

    CallFunction("EVENT_BEGIN", [INT(1006)])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(8.897998809814453), FLOAT(1.7619996070861816), FLOAT(1.804999828338623), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(15.064998626708984), FLOAT(1.1519999504089355), FLOAT(-6.638999938964844), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("begin_async", [INT(1)])
    CallFunction("chr_create", [INT(0), '', '', INT(0)])
    CallFunction("chr_create", [INT(2), '', '', INT(0)])
    CallFunction("chr_create", [INT(3), '', '', INT(0)])
    CallFunction("chr_create", [INT(4), '', '', INT(0)])
    CallFunction("chr_create", [INT(5), '', '', INT(0)])
    CallFunction("chr_create", [INT(6), '', '', INT(0)])
    CallFunction("chr_create", [INT(10), '', '', INT(0)])
    CallFunction("chr_create", [INT(11), '', '', INT(0)])
    CallFunction("chr_create", [INT(118), '', '', INT(0)])
    CallFunction("chr_create", [INT(123), '', '', INT(0)])
    CallFunction("chr_create", [INT(159), '', '', INT(0)])
    CallFunction("chr_create", [INT(10002), '', '', INT(0)])
    CallFunction("chr_create", [INT(10003), '', '', INT(0)])
    CallFunction("end_async", [])
    CallFunction("event_entry_chr", [INT(0), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(2), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(3), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(4), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(5), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(6), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(11), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(118), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(123), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(159), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10002), INT(0), INT(0)])
    CallFunction("event_entry_chr", [INT(10003), INT(0), INT(0)])
    CallFunction("chr_change_skin", [INT(5), 'chr0006_c05', INT(0)])
    CallFunction("chr_set_flag", [INT(118), INT(2)])
    CallFunction("chr_set_flag", [INT(123), INT(2)])
    CallFunction("PARTY_FACE", ['#E_2#M_2#B_0'])
    CallFunction("MoveCar_L1100_VanCar4", [])
    CallFunction("CHR_ERASE", [INT(40870)])
    CallFunction("CHR_ERASE", [INT(40871)])
    CallFunction("MAPOBJ_DISABLE", ['tower'])
    CallFunction("chr_set_flag", [INT(10002), INT(16)])
    CallFunction("chr_create_joint_controller", [INT(4), 'Spine1'])
    CallFunction("chr_create_joint_controller", [INT(4), 'Spine2'])
    CallFunction("chr_set_joint_rot", [INT(4), 'Spine1', INT(10), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_joint_rot", [INT(4), 'Spine2', INT(5), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(4), 'RightForeArm'])
    CallFunction("chr_set_joint_rot", [INT(4), 'RightForeArm', INT(-10), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_create_joint_controller", [INT(10), 'Spine1'])
    CallFunction("chr_create_joint_controller", [INT(10), 'Spine2'])
    CallFunction("chr_create_joint_controller", [INT(10), 'RightForeArm'])
    CallFunction("chr_set_joint_rot", [INT(10), 'RightForeArm', INT(-10), INT(0), INT(0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_face", [INT(123), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(118), '#E_2#M_2#B_0'])
    Command("SetAnimation", [INT(10002), INT(2), 'AniEv55010', INT(0)])
    Command("SetAnimation", [INT(10003), INT(2), 'AniRun', INT(0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(0), INT(10002), 'Ride_Point1', 'AniEv55010', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(159), INT(10002), 'Ride_Point2', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(10), INT(10002), 'Ride_Point3', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(4), INT(10002), 'Ride_Point4', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(11), INT(10002), 'Ride_Point5', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(2), INT(10002), 'Ride_Point6', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(3), INT(10002), 'Ride_Point7', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_CAR_RIDE", [INT(6), INT(10002), 'Ride_Point8', 'AniEv55020', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("CHR_SET_BIKE_RIDE", [INT(5), INT(10003), 'Ride_Point', 'AniEvRideBikeRun', FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10002), FLOAT(7.153999328613281), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(10003), FLOAT(4.0989990234375), FLOAT(0.0), FLOAT(-0.48399996757507324), FLOAT(0.0)])
    CallFunction("wait", [INT(0)])
    CallFunction("chr_look_pos", [INT(4), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), INT(0)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), INT(0)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), INT(0)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), INT(0)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), INT(0)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), INT(0)])
    CallFunction("chr_look_chr", [INT(159), INT(4), INT(0)])
    CallFunction("chr_set_look_ik_influence", [INT(159), FLOAT(0.19999998807907104), INT(0)])
    CallFunction("chr_set_pointlight_param", [INT(10002), FLOAT(0.0), FLOAT(1.299999713897705), FLOAT(0.7999999523162842), FLOAT(0.5), FLOAT(0.5), FLOAT(0.5), FLOAT(1.0), FLOAT(8.0), FLOAT(4.0), FLOAT(0.0), FLOAT(0.0), FLOAT(100.0)])
    CallFunction("chr_set_color", [INT(0), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(159), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(2), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(3), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(6), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(4), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(10), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("chr_set_color", [INT(11), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.7999999523162842), FLOAT(0.0), INT(0), INT(0)])
    CallFunction("event_skip_enable", [])
    CallFunction("map_wait_delay_load", [FLOAT(8.0), FLOAT(1.0)])
    CallFunction("camera_lookat", [FLOAT(7.404998779296875), FLOAT(0.9429998397827148), FLOAT(0.4869999885559082), INT(4), INT(3), INT(-1)])
    CallFunction("chr_set_animeclip_speed", [INT(0), FLOAT(1.5), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(10002), FLOAT(1.5), INT(0)])
    CallFunction("wait", [INT(0)])
    Command("SetAnimation", [INT(4), INT(2), 'AniEvPhoneLookSitLoop', INT(0), INT(1), INT(16)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-20.0), INT(0)])
    CallFunction("sound_play_se", [INT(40580), FLOAT(-10.0), INT(3), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("fade_in", [FLOAT(1.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("mes_effect_coordinate", [INT(1200), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), '12 de julho, 11h00'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_set_se_volume", [INT(40580), FLOAT(-20.0), FLOAT(0.19999998807907104)])
    CallFunction("sound_set_se_volume", [INT(40500), FLOAT(-3.0), FLOAT(0.19999998807907104)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.533998489379883), FLOAT(1.4519996643066406), FLOAT(-0.20899999141693115), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.981998443603516), FLOAT(-100.18698120117188), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.8919992446899414), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(2.6649999618530273), INT(10), INT(2), INT(-1)])
    CallFunction("chr_set_animeclip_speed", [INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_animeclip_speed", [INT(10002), FLOAT(1.0), INT(0)])
    CallFunction("mes_effect_coordinate", [INT(1000), INT(800), FLOAT(2.0)])
    Command("Cmd_text_0D", [INT(500), 'Autobahn - Rota Nordeste', INT(10), '150 selges ao norte de Edith'])
    CallFunction("mes_effect_close_wait", [])
    CallFunction("wait", [INT(1)])
    CallFunction("sound_set_se_volume", [INT(40580), FLOAT(-60.0), FLOAT(0.19999998807907104)])
    CallFunctionFromAnotherScript("sound", "EvCarRunSe", [FLOAT(-6.0), FLOAT(-6.0), FLOAT(-20.0), INT(1)])
    CallFunction("CROSS_FADE", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(7.14900016784668), FLOAT(1.496999740600586), FLOAT(-0.12399998307228088), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.461999893188477), FLOAT(-24.746994018554688), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0439996719360352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.189998626708984), FLOAT(1.497999668121338), FLOAT(-0.10400000214576721), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_set_flag", [INT(6), INT(16)])
    CallFunction("chr_set_shadow_offset", [INT(0), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(159), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(10), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(4), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(11), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(2), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(3), FLOAT(-0.5)])
    CallFunction("chr_set_shadow_offset", [INT(6), FLOAT(-0.5)])
    CallFunction("chr_set_pointlight_enable", [INT(10002), INT(1), ''])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("ui_open_phone_cutin", [INT(1), FLOAT(1.0), INT(123), INT(65535), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    Command("Cmd_text_06", [INT(123), '<#E[3]#M_2#B_0>', INT(11), INT(39381), '<C1>O Jack e a Halle me atualizaram há pouco. Parece que', INT(10), 'as coisas viraram de ponta-cabeça.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(123), '<#E_2#M_2#B_0>', INT(11), INT(39382), '<C1>Deixando isso de lado, consegui identificar a limusine que', INT(10), 'pegou a Agnès e o pessoal ontem à noite.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(123), '<#E_8#M_2#B_0>', INT(11), INT(39383), '<C1>Parece que eles foram para o Gabinete Presidencial', INT(10), 'no Distrito de Vantail, mas não houve nenhuma', INT(10), 'outra movimentação desde então.'])
    CallFunction("wait_prompt", [])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(7.104999542236328), FLOAT(1.4449996948242188), FLOAT(-0.48299992084503174), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.708000183105469), FLOAT(164.8389892578125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.6449999809265137), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(33.19999694824219), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11), '<#E[3]#M_2#B_0>', 'Entendo... Embora já estivéssemos cientes de que a Agnès', INT(10), 'pretendia passar a noite lá.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[32[autoE2]]#M_2#B[03]>', 'É. O René já tinha nos dito isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.3999999761581421)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(4), '<#E_2#M_2#B_0>', 'Ainda assim, seria estranho a Renne e a Dominique', INT(10), 'ficarem também, não seria?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', 'Também tem o fato de que não conseguimos entrar em', INT(10), 'contato com nenhuma delas.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.754999160766602), FLOAT(1.4819998741149902), FLOAT(-0.9029998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.147998809814453), FLOAT(170.0789794921875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1399998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', 'Odeio sugerir isso, mas... Será possível que elas estejam', INT(10), 'sendo mantidas sob prisão domiciliar?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(11), '#E_2#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(11), INT(10), FLOAT(0.5)])
    CallFunction("chr_face", [INT(3), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(3), INT(10), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(2), INT(10), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(6), INT(10), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(3), '<#E_2#M_2#B_0>', 'É uma aposta segura... Especialmente quando o Gabinete', INT(10), 'Presidencial tem uma caçada confidencial atrás do professor.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#L_0#G[5]#M_2#B_0>', '<K><C1>Dominique é de fato uma comparsa dela, enquanto a Agnès', INT(10), 'pode estar colaborando de alguma forma que ainda', INT(10), 'não entendemos...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.281000137329102), FLOAT(1.4699997901916504), FLOAT(-1.5999999046325684), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-2.171999931335449), FLOAT(-139.0009765625), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.060999870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(2), '<#E_8#M_2#B_0>', 'Por outro lado, a Renne só está sendo mantida cativa', INT(10), 'porque foi pega no fogo cruzado... certo?'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(6), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(6), INT(2), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'Essa é uma possibilidade real, sim. Pode ser que elas estejam', INT(10), 'confinadas em partes separadas do Gabinete', INT(10), 'Presidencial, entre outras alternativas...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.454999923706055), FLOAT(1.4730000495910645), FLOAT(0.15099996328353882), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.187999725341797), FLOAT(168.958984375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0850000381469727), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(159), '<#E_0#M_2#B_0>', 'De qualquer forma, elas provavelmente estão em quartos sem', INT(10), 'nenhum dispositivo e zero conexão de rede.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_2#M_2#B_0>', 'Estamos falando da Nº XV: a lendária Kitty. Se ela', INT(10), 'teve as garras cortadas, isso já diz tudo.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("chr_set_display_name", [INT(118), 'Voz de Jovem Homem'])
    Command("Cmd_text_06", [INT(118), '<#L_7#G[4]#M_6#B_0#S_1>', INT(11), INT(39384), '<S5><C1>Minha nossa Aidios! É só uma bomba atrás', INT(10), 'da outra nessa ligação inteira!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("chr_set_display_name", [INT(118), ''])
    CallFunction("camera_set_calc_mode", [INT(1), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.189998626708984), FLOAT(1.5339999198913574), FLOAT(-0.08100000023841858), INT(0), INT(3), INT(-1)])
    CallFunction("camera_eye", [FLOAT(6.697999954223633), FLOAT(1.6479997634887695), FLOAT(-0.8839998245239258), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.227998733520508), FLOAT(1.5049996376037598), FLOAT(-0.10599997639656067), INT(20), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(123), '#E_8#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(5), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(4), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("ui_open_phone_cutin", [INT(1), FLOAT(1.0), INT(123), INT(118), INT(65535), INT(0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(118), '<#E[9]#M_2#B_0#S_0>', INT(11), INT(39385), '<C1>Quando o Inspetor Daswani relatou o caso de Anchorville', INT(10), 'como mais ou menos encerrado, achei que tinha acabado...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(118), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(39386), '<C1>Mas aí ele me ordenou a trabalhar com vocês, e AGORA', INT(10), 'aqui estou eu me metendo numa maratona de', INT(10), 'segredos confidenciais!'])
    CallFunction("wait_prompt", [])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_set_calc_mode", [INT(0), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.9720001220703125), FLOAT(1.4739999771118164), FLOAT(-0.23899996280670166), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.930999755859375), FLOAT(167.8299560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.363999843597412), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(32.09999084472656), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[98[autoE8]]#M_0#B[3]>', 'Foi mal por isso, Nate. Mas ainda tá disposto a', INT(10), 'dar uma força pra gente?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[10[autoE0]]#M_0#B_0>', 'Afinal, temos uma funcionária e algumas associadas', INT(10), 'que provavelmente estão detidas ilegalmente.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.674999237060547), FLOAT(1.5759997367858887), FLOAT(0.5239999294281006), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.5490000247955322), FLOAT(-104.97000122070312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9800000190734863), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(0), '<#E[3]#M_2#B_0>', 'E contra a gente não está um analista qualquer da CID—é o', INT(10), 'René Kincaid, o assessor do presidente e a espada ao', INT(10), 'lado dele.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B[3]>', 'Melhor ter todas as cartas que pudermos na manga, sejam', INT(10), 'elas bracers, informantes... ou até os tiras.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_8#M_2#B_0'])
    CallFunction("chr_face", [INT(11), '#E_8#M_2#B_0'])
    CallFunction("chr_look_chr", [INT(2), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(4), INT(0), FLOAT(0.5)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(118), '<#E_8#M[2]#B_0><KR>', '<C1>Ggh...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.327999114990234), FLOAT(1.4639997482299805), FLOAT(-0.7559998035430908), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.410999298095703), FLOAT(-143.3299560546875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.13100004196167), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_2#B_0>', 'Van...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E[3]#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(2), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.1499999761581421)])
    Command("Cmd_text_06", [INT(2), '<#E_2#M_2#B_0>', 'Por favor, Detetive? A gente agradeceria muito.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.1829986572265625), FLOAT(1.5089998245239258), FLOAT(-0.09999999403953552), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.050998687744141), FLOAT(-26.209999084472656), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7819998264312744), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.875), INT(20), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    CallFunction("chr_look_pos", [INT(4), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(11), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(10), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(2), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(3), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("chr_look_pos", [INT(6), FLOAT(7.191999435424805), FLOAT(1.5359997749328613), FLOAT(-0.10899999737739563), FLOAT(0.5)])
    CallFunction("ui_open_phone_cutin", [INT(1), FLOAT(1.0), INT(118), INT(65535), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(118), '<#E[9]#M_2#B_0>', '<C1>*suspiro* Tá bom, tá bom... Mas só porque é a Agnès!'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(118), '<#E_8#M_2#B[3]>', '<C1>Digo, claro, é a primeira vez que ouço falar dela', INT(10), 'sendo filha do Presidente Gramheart...'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(118), '<#E[32[autoE2]]#M_2#B_0>', '<C1>Mas no fim das contas, ela e o resto de vocês já', INT(10), 'salvaram nossa pele sei lá quantas vezes.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(2), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_0#M_A#B_0'])
    CallFunction("chr_face", [INT(11), '#E_0#M_A#B_0'])
    Command("Cmd_text_06", [INT(0), '<#E_0#M_0#B_0>', '<KR>Heh... Bom ouvir isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(7.049999237060547), FLOAT(1.4829998016357422), FLOAT(-1.0139999389648438), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.2509994506835938), FLOAT(-159.52996826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.5709996223449707), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(3), '<#E_J#M_0#B_0>', 'Essa é sua chance de ganhar uma moral de machão—talvez', INT(10), 'reacender aquela chama entre você e sua garota.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E[98[autoE8]]#M_A#B[03]'])
    Command("Cmd_text_06", [INT(118), '<#E[I]#M_6#B_0><K>', '<C1>Ei, quem te perguntou?! E nós já estamos muito', INT(10), 'caidinhos um pelo outro, muito obrigado!'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.166999816894531), FLOAT(1.5069999694824219), FLOAT(-0.10599997639656067), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(9.451000213623047), FLOAT(-54.56999206542969), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8869998455047607), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.9709997177124023), FLOAT(-67.97000122070312), FLOAT(-0.0), INT(20), INT(2), INT(-1)])
    CallFunction("ui_open_phone_cutin", [INT(1), FLOAT(1.0), INT(118), INT(65535), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.5)])
    Command("Cmd_text_06", [INT(118), '<#E_2#M_2#B_0>', INT(11), INT(39387), '<C1>Pra ser honesto, tô com o inspetor nessa:', INT(10), 'a CID passou dos limites.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(3), '#E_0#M_0#B_0'])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(118), '<#E[9]#M_2#B_0>', INT(11), INT(39388), '<C1>Eles mantiveram todo esse motivo oculto por trás do', INT(10), 'programa espacial em segredo não só do público,', INT(10), 'mas da polícia comum também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(118), '<#E_2#M_2#B[3]>', INT(11), INT(39389), "<C1>E trancafiar civis é a gota d'água,", INT(10), 'mesmo SE uma delas for a filha do presidente...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.0839996337890625), FLOAT(1.4699997901916504), FLOAT(-0.1419999599456787), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.130996704101562), FLOAT(161.90997314453125), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.3129997253417969), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    Command("Cmd_text_06", [INT(118), '<#E[32[autoE2]]#M_2#B_0>', INT(11), INT(39390), '<C1>Isso é desculpa suficiente pra ajudar um pouco até o', INT(10), 'inspetor conseguir voltar.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(118), '<#L_7#G[4]#M_2#B_0>', INT(11), INT(39391), '<C1>M-Mas só dentro dos limites da lei, entenderam?!', INT(10), 'Não tô a fim de perder meu distintivo aqui!'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E_2#M_A#B_0'])
    CallFunction("chr_face", [INT(10), '#E_0#M_0#B_0'])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(0), '<#E[98[autoE8]]#M_0#B[03]>', 'Tá, tá, a gente ouviu. Mas falando sério. Isso', INT(10), 'faz uma baita diferença.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.181999206542969), FLOAT(1.488999843597412), FLOAT(-0.08699998259544373), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-0.22899997234344482), FLOAT(-70.97000122070312), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7730000019073486), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.170999526977539), FLOAT(1.4879999160766602), FLOAT(-0.1199999749660492), INT(20), INT(2), INT(-1)])
    CallFunction("chr_face", [INT(118), '#E_8#M_2#B_0'])
    CallFunction("ui_open_phone_cutin", [INT(1), FLOAT(1.0), INT(123), INT(118), INT(65535), INT(0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    Command("Cmd_text_06", [INT(123), '<#L_0#G[2]#M_0#B_0>', '<C1>Hehe. Bem, agora que isso tá resolvido, talvez a gente', INT(10), 'deva marcar um pequeno encontro.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(118), '#L_0#G[2]#M_2#B_0'])
    Command("Cmd_text_06", [INT(123), '<#E[1]#M_0#B_0>', '<C1>O que me lembra: A Renne pode ter sido furada,', INT(10), 'mas eu consegui entrar em contato com os colegas', INT(10), 'dela do Conselho Estudantil.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(123), '<#E_0#M_0#B_0>', '<C1>Aparentemente, eles estão organizando a própria', INT(10), 'busca... Se importam se eu chamar eles, já que', INT(10), 'vocês estão no mesmo barco?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_2#M_0#B_0>', '<K>Sempre servindo de ponte. Manda ver.'])
    CallFunction("wait_prompt", [])
    CallFunction("ui_close_cutin", [INT(1), FLOAT(0.0)])
    CallFunction("wait", [FLOAT(0.2999999523162842)])
    CallFunction("camera_lookat", [FLOAT(6.831998825073242), FLOAT(1.4609999656677246), FLOAT(-0.5389997959136963), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(4.730998992919922), FLOAT(-123.32998657226562), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.119999885559082), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_face", [INT(2), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(10), '#E_2#M_2#B_0'])
    CallFunction("chr_face", [INT(3), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(4), '<#E_8#M_2#B_0>', 'Acho que é natural que o Albert e a Odette estejam', INT(10), 'mortos de preocupação.'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(10), INT(4), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.19999998807907104)])
    Command("Cmd_text_06", [INT(10), '<#L_0#G[2]#M_0#B_0>', 'Mas a Renne realmente endureceu eles, não foi?', INT(10), 'Ter eles do nosso lado deve nos deixar respirar', INT(10), 'mais aliviados.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(10), '<#L[#70s10[autoL0]]#G[2]#M_2#B[3]>', 'Ah, e aproveitando, por que eu não chamo a Rixia', INT(10), 'e a Nina também?'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E_8#M_2#B_0>', '<K>Eh... Eu não recomendaria isso.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.68699836730957), FLOAT(1.5079998970031738), FLOAT(0.0029999995604157448), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.451000213623047), FLOAT(-157.52996826171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0729999542236328), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("chr_look_chr", [INT(10), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(10), '<#E[#70s98]#M[2]#B_0>', 'Hã?<w600> Ah, é. A Rixia tá ocupada com coisas da Heiyue,', INT(10), 'né?'])
    CallFunction("wait", [FLOAT(0.7999999523162842)])
    CallFunction("chr_face", [INT(10), '#L_0#G[2]#M_2#B_0'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_reset", [INT(10), FLOAT(0.5)])
    CallFunction("chr_set_joint_rot", [INT(10), 'Spine1', INT(15), INT(0), INT(0), INT(0), FLOAT(0.5), INT(3)])
    CallFunction("chr_set_joint_rot", [INT(10), 'Spine2', INT(5), INT(0), INT(0), INT(0), FLOAT(0.5), INT(0)])
    Command("SetAnimation", [INT(10), INT(2), 'AniEvPhoneLookSit', INT(-1), INT(1), INT(16)])
    CallFunction("wait", [FLOAT(0.5)])
    CallFunction("chr_set_joint_rot", [INT(10), 'RightForeArm', INT(-10), INT(0), INT(0), INT(0), FLOAT(0.5), INT(0)])
    Command("Cmd_text_06", [INT(10), '<#E_8#M_2#B_0>', 'Quanto à Nina... Hmm... Acho que não tem show da', INT(10), 'La Revue hoje...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.215000152587891), FLOAT(1.4730000495910645), FLOAT(-1.1619997024536133), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(5.890998840332031), FLOAT(-171.3699951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.305999755859375), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.099998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.4119997024536133), INT(20), INT(2), INT(-1)])
    Command("Cmd_text_06", [INT(123), '<#E_2#M_2#B_0><K>', '<C1>Falando na Heiyue, sobre aquela informação deles e', INT(10), 'da Marduk que discutimos...'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_face", [INT(4), '#E_2#M_2#B_0'])
    Command("Cmd_text_06", [INT(3), '<#E_0#M_2#B_0>', 'Certo. O Velho Gien é outra história, mas eu', INT(10), 'provavelmente consigo rastrear a Ashen.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(6), '<#E_2#M_2#B_0>', 'A propósito, a Mirabel chegou à guarnição da capital', INT(10), 'aproximadamente duas horas atrás na aeronave de', INT(10), 'alta velocidade da nossa empresa...'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.477998733520508), FLOAT(1.4829998016357422), FLOAT(0.3859999179840088), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(6.01099967956543), FLOAT(176.3499755859375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5209999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.5979998111724854), INT(5), INT(0), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(0.5), FLOAT(0.2999999523162842)])
    CallFunction("chr_set_flag", [INT(0), INT(16)])
    CallFunction("chr_set_flag", [INT(159), INT(16)])
    CallFunction("wait", [FLOAT(1.299999713897705)])
    CallFunction("chr_face", [INT(159), '#E[1]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.5)])
    CallFunction("wait", [FLOAT(0.6999998092651367)])
    CallFunction("camera_lookat", [FLOAT(7.048999786376953), FLOAT(1.4930000305175781), FLOAT(0.4649999141693115), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.6710000038146973), FLOAT(-99.55697631835938), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.0439996719360352), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(31.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    Command("Cmd_text_06", [INT(159), '<#E_0#M_0#B_0><KR>', '(Pela Nina, ela quer dizer Nina Fenly, né? Aquela que', INT(10), 'se revelou ser uma santa especial?)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(11), INT(159), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(0), '<#E[#70s32[autoE2]]#M_2#B[3]>', '(Já tá por dentro, é...? Mas, sim. Aposto dez contra um', INT(10), 'que ela tá se mexendo daquele lado.)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.920999526977539), FLOAT(1.5229997634887695), FLOAT(0.5019998550415039), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(0.7689998149871826), FLOAT(-16.156997680664062), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1729998588562012), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(31.699996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(3.0), FLOAT(1.0)])
    CallFunction("CHR_ERASE", [INT(4)])
    CallFunction("chr_set_flag", [INT(11), INT(16)])
    CallFunction("chr_look_chr", [INT(11), INT(0), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(11), FLOAT(0.19999998807907104), FLOAT(0.5)])
    Command("SetAnimation", [INT(11), INT(2), 'AniEv55255', INT(0), FLOAT(0.5999999046325684), INT(16)])
    CallFunction("sound_play_se", [INT(41040), FLOAT(-6.0), FLOAT(0.0), FLOAT(0.0), FLOAT(1.0), INT(-1), INT(0), INT(-1)])
    CallFunction("wait", [FLOAT(1.5)])
    Command("Cmd_text_06", [INT(11), '<#E_2#M_2#B[3]>', '<K>(Todos os membros da guilda de rank A e acima foram', INT(10), 'notificados, a propósito.)'])
    CallFunction("wait_prompt", [])
    CallFunction("chr_look_chr", [INT(159), INT(11), FLOAT(0.5)])
    CallFunction("chr_set_look_ik_influence", [INT(159), FLOAT(0.19999998807907104), FLOAT(0.5)])
    CallFunction("chr_face", [INT(0), '#L_0#G[2]#M_2#B[3]'])
    CallFunction("chr_face", [INT(159), '#L_0#G[2]#M_2#B_0'])
    CallFunction("EMO_PA", [INT(0), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("EMO_PA", [INT(159), INT(0), INT(0), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    CallFunction("camera_lookat", [FLOAT(7.256999969482422), FLOAT(1.494999885559082), FLOAT(0.20800000429153442), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(7.451000213623047), FLOAT(131.26995849609375), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(1.1059999465942383), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(34.59999084472656), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(7.288999557495117), FLOAT(1.496999740600586), FLOAT(0.24299997091293335), INT(20), INT(2), INT(-1)])
    CallFunction("CHR_SHOW", [INT(4)])
    CallFunction("chr_set_flag", [INT(5), INT(16)])
    CallFunction("chr_set_flag", [INT(10003), INT(16)])
    Command("Cmd_text_06", [INT(11), '<#E_0#M_0#B_0>', 'Ou foi o que o Mestre da Guilda Evans me disse quando', INT(10), 'chegou para ajudar a filial de Edith ontem à noite.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(159), '<#E_8#M_2#B_0>', 'Evans... Aquele cara que dizem ser forte pra caramba?'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.420000076293945), FLOAT(1.5489997863769531), FLOAT(0.5059998035430908), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(3.8909997940063477), FLOAT(-119.64999389648438), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.9539999961853027), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(10.0), FLOAT(1.0)])
    CallFunction("chr_look_chr", [INT(5), INT(0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(5), '<#E_0#M_2#B_0>', '<C1>Ah, sim. O eminente bracer rank S que une a sede', INT(10), 'da guilda em Leman e as filiais transcontinentais.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(5), '<#E_2#M_2#B_0>', '<C1>Sem dúvida ele é um indivíduo notável, sendo', INT(10), 'o veterano do Cassius.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s32[autoE2]]#M_2#B[7]>', 'Deve ser, se até você tá elogiando ele, Mestre... Não', INT(10), 'que eu não tenha ouvido uns rumores também.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s98[autoE8]]#M_0#B_0>', 'Cara, como seria bom ter um veterano desses do nosso', INT(10), 'lado. O cara é basicamente uma apelação ambulante.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(6.94999885559082), FLOAT(1.5269999504089355), FLOAT(0.312999963760376), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(11.570999145507812), FLOAT(144.54998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.870999813079834), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(27.199996948242188), INT(0), INT(3), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(2.0), FLOAT(0.5)])
    Command("Cmd_text_06", [INT(11), '<#E_8#M_2#B_0>', 'Isso pode ser difícil... Por mais confiável que ele seja,', INT(10), 'tem muita coisa pesando nos ombros dele.'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(11), '<#E[3]#M_2#B_0>', 'Alguém na posição dele não pode se opor diretamente à', INT(10), 'administração presidencial. Por isso Zin e eu estamos', INT(10), 'ao seu dispor.'])
    CallFunction("wait", [INT(1)])
    CallFunction("chr_face", [INT(11), '#E_2#M_A#B_0'])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_06", [INT(0), '<#E[#70s32[autoE2]]#M_0#B[03]>', 'Heh... Nós dois, enfrentando o René? Pode', INT(10), 'acreditar que eu topo na hora.'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("camera_lookat", [FLOAT(7.569999694824219), FLOAT(1.495999813079834), FLOAT(0.37599992752075195), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(8.530998229980469), FLOAT(146.54998779296875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.7239999771118164), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(20.599998474121094), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(0.8339998722076416), INT(20), INT(2), INT(-1)])
    CallFunction("DOF_ON", [FLOAT(1.0), FLOAT(0.5)])
    CallFunction("chr_face", [INT(159), '#E[#70s98[autoE8]]#M_0#B_0'])
    CallFunction("chr_look_chr", [INT(159), INT(0), FLOAT(0.5)])
    CallFunction("EMO_HIYAASE", [INT(159), INT(0), FLOAT(-0.0299999937415123), INT(0), FLOAT(1.0)])
    CallFunction("wait", [INT(1)])
    Command("Cmd_text_06", [INT(159), '<#E_8#M[0]#B_0>', '(O que tá rolando entre esses dois? Eles pareciam', INT(10), 'amiguinhos demais na Ilha Nemeth também...)'])
    CallFunction("wait_prompt", [])
    CallFunction("mes_subtitle_close_wait", [INT(65535)])
    CallFunction("sound_stop_bgm", [INT(4), INT(0)])
    CallFunctionFromAnotherScript("sound", "StopEnvSe", [INT(1)])
    CallFunction("fade_out", [FLOAT(1.0), INT(0), FLOAT(1.0), INT(0)])
    CallFunction("fade_wait", [INT(0)])
    CallFunction("wait", [INT(3)])
    CallFunction("EVENT_FINALIZE", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2b71e
    set_current_function("EV_04_01_00_END")
    add_struct(
	id = 46,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 15,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions EV_04_01_00_END

    CallFunction("SHOW_EYECATCH", [INT(1)])
    CallFunction("EVENT_NEXT", [INT(0), INT(0)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()
#-------------------------
#original file addr: 0x2b757
    set_current_function("Insa_01")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9200), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0006_c05', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point3', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.9939999580383301), UNDEF(0x0), FLOAT(0.08899998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(21.399993896484375), UNDEF(0x0), FLOAT(-65.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.439998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.9939999580383301), UNDEF(0x0), FLOAT(0.08899998664855957), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.599998474121094), UNDEF(0x0), FLOAT(-165.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.439998626708984), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_01

    CallFunction("EVENT_BEGIN", [INT(9200)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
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
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0000_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5003_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr5005_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr0006_c05', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'veh5001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_3"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point3', LoadVar("VAR_2"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_5"), 'Ride_Point', LoadVar("VAR_4"), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55010', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEvRideBikeRun', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(3.0), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_5"), FLOAT(5.5), INT(0), INT(-1), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(3.0), FLOAT(0.9939999580383301), FLOAT(0.08899998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(21.399993896484375), FLOAT(-65.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.439998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.0), FLOAT(0.9939999580383301), FLOAT(0.08899998664855957), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.599998474121094), FLOAT(-165.0), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.439998626708984), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_43")

    JumpWhenFalse("Loc_42", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_43')

    Label("Loc_42")

    AssignVar("VAR_6", UNDEF(0x0))
    SAVERESULT(0)
    POP(24)
    Return()
#-------------------------
#original file addr: 0x2bd4a
    set_current_function("Insa_03")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9202), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point3', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point4', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(3.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.9939999580383301), UNDEF(0x0), FLOAT(0.08899998664855957), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(40), UNDEF(0x0), FLOAT(-120.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.0), UNDEF(0x0), FLOAT(0.9939999580383301), UNDEF(0x0), FLOAT(0.08899998664855957), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [INT(30), UNDEF(0x0), FLOAT(-160.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), FLOAT(2.5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_03

    CallFunction("EVENT_BEGIN", [INT(9202)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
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
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0000_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5001_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr5003_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr0004_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_4"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point3', LoadVar("VAR_3"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point4', LoadVar("VAR_2"), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55010', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(3.0), INT(0), INT(0), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(3.0), FLOAT(0.9939999580383301), FLOAT(0.08899998664855957), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [INT(40), FLOAT(-120.0), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(3.0), FLOAT(0.9939999580383301), FLOAT(0.08899998664855957), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [INT(30), FLOAT(-160.0), FLOAT(0.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), FLOAT(2.5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_45")

    JumpWhenFalse("Loc_44", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_45')

    Label("Loc_44")

    AssignVar("VAR_5", UNDEF(0x0))
    SAVERESULT(0)
    POP(20)
    Return()
#-------------------------
#original file addr: 0x2c29c
    set_current_function("Insa_06")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9205), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vplane041', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1000), UNDEF(0x0), INT(1000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1001.699951171875), UNDEF(0x0), FLOAT(1009.0), UNDEF(0x0), FLOAT(6.439998626708984), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(28.699996948242188), UNDEF(0x0), FLOAT(159.199951171875), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(45.029998779296875), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(47.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1001.699951171875), UNDEF(0x0), FLOAT(1006.510009765625), UNDEF(0x0), FLOAT(6.439998626708984), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.399993896484375), UNDEF(0x0), FLOAT(132.89996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.63999938964844), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(47.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_06

    CallFunction("EVENT_BEGIN", [INT(9205)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'vplane041', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(1000), INT(1000), INT(0), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(1001.699951171875), FLOAT(1009.0), FLOAT(6.439998626708984), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(28.699996948242188), FLOAT(159.199951171875), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(45.029998779296875), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(47.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1001.699951171875), FLOAT(1006.510009765625), FLOAT(6.439998626708984), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.399993896484375), FLOAT(132.89996337890625), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(40.63999938964844), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(47.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_47")

    JumpWhenFalse("Loc_46", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_47')

    Label("Loc_46")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2c52d
    set_current_function("Insa_07")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9206), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vplane041', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1000), UNDEF(0x0), INT(1000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1000.0), UNDEF(0x0), FLOAT(1012.0), UNDEF(0x0), FLOAT(8.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-15.0), UNDEF(0x0), FLOAT(138.199951171875), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1003.280029296875), UNDEF(0x0), FLOAT(1006.0), UNDEF(0x0), FLOAT(0.6399998664855957), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(23.79999542236328), UNDEF(0x0), FLOAT(159.0), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_07

    CallFunction("EVENT_BEGIN", [INT(9206)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'vplane041', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(1000), INT(1000), INT(0), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(1000.0), FLOAT(1012.0), FLOAT(8.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-15.0), FLOAT(138.199951171875), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(50.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1003.280029296875), FLOAT(1006.0), FLOAT(0.6399998664855957), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(23.79999542236328), FLOAT(159.0), FLOAT(-0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(50.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_49")

    JumpWhenFalse("Loc_48", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_49')

    Label("Loc_48")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2c7be
    set_current_function("Insa_08")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9207), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vplane040', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1000), UNDEF(0x0), INT(1000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(997.81982421875), UNDEF(0x0), FLOAT(1016.0), UNDEF(0x0), FLOAT(1.7799997329711914), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-29.699996948242188), UNDEF(0x0), FLOAT(-138.0999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(997.81982421875), UNDEF(0x0), FLOAT(1011.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(-1.6999998092651367), UNDEF(0x0), FLOAT(-157.89996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_08

    CallFunction("EVENT_BEGIN", [INT(9207)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'vplane040', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(1000), INT(1000), INT(0), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(997.81982421875), FLOAT(1016.0), FLOAT(1.7799997329711914), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-29.699996948242188), FLOAT(-138.0999755859375), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(50.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(997.81982421875), FLOAT(1011.0), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(-1.6999998092651367), FLOAT(-157.89996337890625), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(50.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_51")

    JumpWhenFalse("Loc_50", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_51')

    Label("Loc_50")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2ca4f
    set_current_function("Insa_08b")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9208), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'vplane040', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(1000), UNDEF(0x0), INT(1000), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1004.2099609375), UNDEF(0x0), FLOAT(1010.0), UNDEF(0x0), FLOAT(10.59000015258789), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.69999694824219), UNDEF(0x0), FLOAT(147.89996337890625), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(1001.5498046875), UNDEF(0x0), FLOAT(1010.0), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(44.399993896484375), UNDEF(0x0), FLOAT(96.19998168945312), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(50.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_08b

    CallFunction("EVENT_BEGIN", [INT(9208)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
    AssignVar("VAR_0", UNDEF(0x0))
    AssignVar("VAR_1", add(INT(40000), INT(100)))
    SetVarToAnotherVarValue("VAR_0", input="VAR_1")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'vplane040', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), INT(1000), INT(1000), INT(0), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(1004.2099609375), FLOAT(1010.0), FLOAT(10.59000015258789), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(32.69999694824219), FLOAT(147.89996337890625), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(50.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(1001.5498046875), FLOAT(1010.0), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(44.399993896484375), FLOAT(96.19998168945312), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(50.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_53")

    JumpWhenFalse("Loc_52", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_53')

    Label("Loc_52")

    AssignVar("VAR_1", UNDEF(0x0))
    SAVERESULT(0)
    POP(4)
    Return()
#-------------------------
#original file addr: 0x2cce0
    set_current_function("Insa_10")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9210), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5001_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5007_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5114_c10', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0006_c05', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e09kmo90', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[7]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[2]#M[E]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point3', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point4', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point5', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point6', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point7', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point8', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(3.3999996185302734), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(6.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-2), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(3.989999771118164), UNDEF(0x0), FLOAT(0.6899998188018799), UNDEF(0x0), FLOAT(-0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.199996948242188), UNDEF(0x0), FLOAT(68.89999389648438), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.85999870300293), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(4.039999008178711), UNDEF(0x0), FLOAT(0.6899998188018799), UNDEF(0x0), FLOAT(-1.419999599456787), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(26.599998474121094), UNDEF(0x0), FLOAT(26.699996948242188), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.85999870300293), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_10

    CallFunction("EVENT_BEGIN", [INT(9210)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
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
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", add(INT(40000), INT(108)))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    AssignVar("VAR_9", UNDEF(0x0))
    AssignVar("VAR_10", add(INT(40000), INT(109)))
    SetVarToAnotherVarValue("VAR_9", input="VAR_10")
    AssignVar("VAR_10", UNDEF(0x0))
    AssignVar("VAR_11", add(INT(40000), INT(110)))
    SetVarToAnotherVarValue("VAR_10", input="VAR_11")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0000_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5001_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'chr0002_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr5003_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr0004_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_6"), 'chr5005_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_7"), 'chr5007_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_10"), 'chr5114_c10', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_8"), 'chr0006_c05', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_9"), 'veh5001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [INT(40801), 'e09kmo90', '', INT(0)])
    CallFunction("chr_face", [LoadVar("VAR_7"), '#E[7]#M[2]#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_4"), '#E[2]#M[E]#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E_2#M_2#B_0'])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_10"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point3', LoadVar("VAR_7"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point4', LoadVar("VAR_3"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point5', LoadVar("VAR_2"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point6', LoadVar("VAR_5"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point7', LoadVar("VAR_6"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point8', LoadVar("VAR_4"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_9"), 'Ride_Point', LoadVar("VAR_8"), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55010', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_10"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_9"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_8"), INT(2), 'AniEvRideBikeRun', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(3.3999996185302734), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_9"), FLOAT(6.0), INT(0), INT(-2), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(3.989999771118164), FLOAT(0.6899998188018799), FLOAT(-0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.199996948242188), FLOAT(68.89999389648438), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.85999870300293), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(4.039999008178711), FLOAT(0.6899998188018799), FLOAT(-1.419999599456787), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(26.599998474121094), FLOAT(26.699996948242188), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.85999870300293), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_55")

    JumpWhenFalse("Loc_54", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_55')

    Label("Loc_54")

    AssignVar("VAR_11", UNDEF(0x0))
    SAVERESULT(0)
    POP(44)
    Return()
#-------------------------
#original file addr: 0x2d686
    set_current_function("Insa_11")
    add_struct(
	id = 13,
	nb_sth1 = 0x0,
	array2 = [INT(9211), UNDEF(0x0)],
    )

    add_struct(
	id = 95,
	nb_sth1 = 0x0,
	array2 = [FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 80,
	nb_sth1 = 0x0,
	array2 = [INT(65533), UNDEF(0x0), INT(2), UNDEF(0x0)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh0001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0000_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5120', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0002_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5003_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0004_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5005_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr5007_c15', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'chr0006_c05', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'veh5001', UNDEF(0x0), '', UNDEF(0x0), UNDEF(0x0), UNDEF(0x3)],
    )

    add_struct(
	id = 64,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), 'e09kmo90', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[7]#M[2]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E[2]#M[E]#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 66,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), '#E_2#M_2#B_0', UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point1', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point2', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point3', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point4', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point6', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point7', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point8', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point', UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55010', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55185', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEv55020', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(1), UNDEF(0x0), INT(47), UNDEF(0x0), UNDEF(0x0), UNDEF(0x2), INT(2), UNDEF(0x0), 'AniEvRideBikeRun', UNDEF(0x0), INT(0), UNDEF(0x0), FLOAT(1.0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(6.799999237060547), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), FLOAT(4.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(-1), UNDEF(0x0), INT(0), UNDEF(0x0)],
    )

    add_struct(
	id = 58,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), 'Ride_Point4', UNDEF(0x0), INT(40801), UNDEF(0x0)],
    )

    add_struct(
	id = 85,
	nb_sth1 = 0x0,
	array2 = [INT(40801), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), FLOAT(0.49000000953674316), UNDEF(0x0), FLOAT(0.19999998807907104), UNDEF(0x0), FLOAT(180.0), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'e45lig00', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), UNDEF(0x0), UNDEF(0x3), FLOAT(1.9189996719360352), UNDEF(0x0), FLOAT(0.37099993228912354), UNDEF(0x0), INT(0), UNDEF(0x0), INT(180), UNDEF(0x0), INT(0), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'light_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 59,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'e45lig00', UNDEF(0x0)],
    )

    add_struct(
	id = 60,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), '', UNDEF(0x0), '', UNDEF(0x0)],
    )

    add_struct(
	id = 62,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), FLOAT(-0.25899994373321533), UNDEF(0x0), FLOAT(0.812999963760376), UNDEF(0x0), FLOAT(0.6940000057220459), UNDEF(0x0), INT(0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(90), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 61,
	nb_sth1 = 0x0,
	array2 = [UNDEF(0x0), UNDEF(0x2), INT(0), UNDEF(0x0), 'light_on', UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(1), UNDEF(0x0)],
    )

    add_struct(
	id = 118,
	nb_sth1 = 0x0,
	array2 = [INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(0.5499999523162842), UNDEF(0x0), FLOAT(0.09000000357627869), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(18.29999542236328), UNDEF(0x0), FLOAT(-155.0999755859375), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(5.5), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(0), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 52,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.0), UNDEF(0x0), FLOAT(0.4299999475479126), UNDEF(0x0), FLOAT(0.09000000357627869), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 54,
	nb_sth1 = 0x0,
	array2 = [FLOAT(32.399993896484375), UNDEF(0x0), FLOAT(-128.5), UNDEF(0x0), FLOAT(0.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 49,
	nb_sth1 = 0x0,
	array2 = [FLOAT(6.439998626708984), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 51,
	nb_sth1 = 0x0,
	array2 = [FLOAT(40.0), UNDEF(0x0), INT(5), UNDEF(0x0), INT(3), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(5), UNDEF(0x0)],
    )

    add_struct(
	id = 128,
	nb_sth1 = 0x0,
	array2 = [INT(1), UNDEF(0x0)],
    )

#Instructions Insa_11

    CallFunction("EVENT_BEGIN", [INT(9211)])
    CallFunction("fade_in", [FLOAT(0.0), INT(0), FLOAT(0.0), INT(0)])
    CallFunction("chr_set_flag", [INT(65533), INT(2)])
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
    AssignVar("VAR_8", UNDEF(0x0))
    AssignVar("VAR_9", add(INT(40000), INT(108)))
    SetVarToAnotherVarValue("VAR_8", input="VAR_9")
    AssignVar("VAR_9", UNDEF(0x0))
    AssignVar("VAR_10", add(INT(40000), INT(109)))
    SetVarToAnotherVarValue("VAR_9", input="VAR_10")
    CallFunction("chr_create", [LoadVar("VAR_0"), 'veh0001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_1"), 'chr0000_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_2"), 'chr5120', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_5"), 'chr0002_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_3"), 'chr5003_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_4"), 'chr0004_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_6"), 'chr5005_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_7"), 'chr5007_c15', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_8"), 'chr0006_c05', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [LoadVar("VAR_9"), 'veh5001', '', or1(or1(INT(8), INT(4)), INT(16))])
    CallFunction("chr_create", [INT(40801), 'e09kmo90', '', INT(0)])
    CallFunction("chr_face", [LoadVar("VAR_7"), '#E[7]#M[2]#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_4"), '#E[2]#M[E]#B_0'])
    CallFunction("chr_face", [LoadVar("VAR_3"), '#E_2#M_2#B_0'])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point1', LoadVar("VAR_1"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point2', LoadVar("VAR_2"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point3', LoadVar("VAR_7"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point4', LoadVar("VAR_4"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point6', LoadVar("VAR_3"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point7', LoadVar("VAR_5"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point8', LoadVar("VAR_6"), INT(0), INT(0), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_9"), 'Ride_Point', LoadVar("VAR_8"), INT(0), INT(0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_0"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_1"), INT(2), 'AniEv55010', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_2"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_7"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_4"), INT(2), 'AniEv55185', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_3"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_5"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_6"), INT(2), 'AniEv55020', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_9"), INT(2), 'AniRun', INT(0), FLOAT(1.0), INT(0)])
    Command("SetAnimation", [LoadVar("VAR_8"), INT(2), 'AniEvRideBikeRun', INT(0), FLOAT(1.0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_0"), FLOAT(6.799999237060547), INT(0), INT(0), INT(0)])
    CallFunction("chr_set_pos", [LoadVar("VAR_9"), FLOAT(4.0), INT(0), INT(-1), INT(0)])
    CallFunction("chr_attach_chr", [LoadVar("VAR_0"), 'Ride_Point4', INT(40801), FLOAT(0.0), FLOAT(0.0), FLOAT(0.0)])
    CallFunction("chr_set_pos", [INT(40801), FLOAT(0.0), FLOAT(0.49000000953674316), FLOAT(0.19999998807907104), FLOAT(180.0)])
    CallFunction("chr_attach_load_model", [LoadVar("VAR_0"), INT(0), 'e45lig00', INT(0)])
    CallFunction("chr_attach_obj", [LoadVar("VAR_0"), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [LoadVar("VAR_0"), INT(0), subtract(FLOAT(6.663000106811523), FLOAT(7.153999328613281)), FLOAT(1.9189996719360352), FLOAT(0.37099993228912354), INT(0), INT(180), INT(0), INT(1), INT(1), INT(1)])
    CallFunction("chr_attach_play_animeclip", [LoadVar("VAR_0"), INT(0), 'light_on', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("chr_attach_load_model", [LoadVar("VAR_9"), INT(0), 'e45lig00', INT(0)])
    CallFunction("chr_attach_obj", [LoadVar("VAR_9"), INT(0), '', ''])
    CallFunction("chr_attach_set_offset", [LoadVar("VAR_9"), INT(0), FLOAT(-0.25899994373321533), FLOAT(0.812999963760376), FLOAT(0.6940000057220459), INT(0), INT(0), INT(90), INT(1), INT(1), INT(1)])
    CallFunction("chr_attach_play_animeclip", [LoadVar("VAR_9"), INT(0), 'light_on', FLOAT(0.0), INT(1), INT(0)])
    CallFunction("set_flag", [INT(3)])
    CallFunction("camera_lookat", [FLOAT(6.0), FLOAT(0.5499999523162842), FLOAT(0.09000000357627869), INT(0), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(18.29999542236328), FLOAT(-155.0999755859375), FLOAT(0.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(5.5), INT(0), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(0), INT(3), INT(-1)])
    CallFunction("camera_lookat", [FLOAT(6.0), FLOAT(0.4299999475479126), FLOAT(0.09000000357627869), INT(5), INT(3), INT(-1)])
    CallFunction("camera_rotate", [FLOAT(32.399993896484375), FLOAT(-128.5), FLOAT(0.0), INT(5), INT(3), INT(-1)])
    CallFunction("camera_distance", [FLOAT(6.439998626708984), INT(5), INT(3), INT(-1)])
    CallFunction("camera_fov", [FLOAT(40.0), INT(5), INT(3), INT(-1)])
    CallFunction("wait", [INT(5)])

    Label("Loc_57")

    JumpWhenFalse("Loc_56", INT(1))
    CallFunction("wait", [INT(1)])
    JUMP('Loc_57')

    Label("Loc_56")

    AssignVar("VAR_10", UNDEF(0x0))
    SAVERESULT(0)
    POP(40)
    Return()

    compile()

script()