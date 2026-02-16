from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "blackjack",
	varin= [],
	varout= [],
    )
    add_function(
	name= "BlackJack_Help",
	input_args  = [],
	output_args = [],
	b0= 0x0,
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
	name= "wait_prompt",
	input_args  = [],
	output_args = [],
	b0= 0x1,
	b1= 0x0,
    )

#-------------------------
#original file addr: 0x47c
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
#original file addr: 0x489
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
#original file addr: 0x49f
    set_current_function("BlackJack_Help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Blackjack Guide', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = 1,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The player plays against the dealer one on one.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Five tokens are required for each game.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>52 playing cards are used, excluding the jokers.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>An ace counts as a 1 or an 11. The hand', UNDEF(0x0), INT(10), UNDEF(0x0), 'with a value closest to 21 will win.', UNDEF(0x0), INT(10), UNDEF(0x0), '(If the value is higher than 21, the hand will be', UNDEF(0x0), INT(10), UNDEF(0x0), 'a bust.)', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A hand of two cards that add up to 21 is a blackjack.', UNDEF(0x0), INT(10), UNDEF(0x0), 'This hand is even stronger than having three or more', UNDEF(0x0), INT(10), UNDEF(0x0), 'cards that total 21.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>A hand of seven cards that is assembled', UNDEF(0x0), INT(10), UNDEF(0x0), 'without busting, is a seven-card hand.', UNDEF(0x0), INT(10), UNDEF(0x0), 'This trumps all other hands, including the blackjack.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>First, the player and the dealer are dealt two cards', UNDEF(0x0), INT(10), UNDEF(0x0), "each, and the game begins with the player's turn.", UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>To add another card, choose HIT.', UNDEF(0x0), INT(10), UNDEF(0x0), 'To continue with the current hand, choose STAND.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), "<C1>If the dealer's cards total 16 or less, they will", UNDEF(0x0), INT(10), UNDEF(0x0), 'pick HIT.', UNDEF(0x0), INT(10), UNDEF(0x0), 'If they total 17 or more, they will pick STAND.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>If the player wins, they can walk away with the prize', UNDEF(0x0), INT(10), UNDEF(0x0), 'money or they can continue playing.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>The more winning stars received, the higher the', UNDEF(0x0), INT(10), UNDEF(0x0), 'reward.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Obtain five stars to get the maximum prize money.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

#Instructions BlackJack_Help

    Command("Cmd_text_08", [INT(65535), '<C1>Blackjack Guide', INT(22)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    Command("Cmd_text_08", [INT(65535), '<C1>The player plays against the dealer one on one.', INT(10), 'Five tokens are required for each game.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>52 playing cards are used, excluding the jokers.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>An ace counts as a 1 or an 11. The hand', INT(10), 'with a value closest to 21 will win.', INT(10), '(If the value is higher than 21, the hand will be', INT(10), 'a bust.)', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>A hand of two cards that add up to 21 is a blackjack.', INT(10), 'This hand is even stronger than having three or more', INT(10), 'cards that total 21.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>A hand of seven cards that is assembled', INT(10), 'without busting, is a seven-card hand.', INT(10), 'This trumps all other hands, including the blackjack.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>First, the player and the dealer are dealt two cards', INT(10), "each, and the game begins with the player's turn.", INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>To add another card, choose HIT.', INT(10), 'To continue with the current hand, choose STAND.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), "<C1>If the dealer's cards total 16 or less, they will", INT(10), 'pick HIT.', INT(10), 'If they total 17 or more, they will pick STAND.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>If the player wins, they can walk away with the prize', INT(10), 'money or they can continue playing.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>The more winning stars received, the higher the', INT(10), 'reward.', INT(10), 'Obtain five stars to get the maximum prize money.', INT(22)])
    CallFunction("wait_prompt", [])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()