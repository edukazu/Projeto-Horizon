from disasm.ED9Assembler import *

def script():

    create_script_header(
	name= "poker",
	varin= [],
	varout= [],
    )
    add_function(
	name= "Poker_Help",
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
#original file addr: 0x3c8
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
#original file addr: 0x3d5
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
#original file addr: 0x3eb
    set_current_function("Poker_Help")
    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Guia de Pôquer', UNDEF(0x0), INT(22), UNDEF(0x0)],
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
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>O jogador joga contra o dealer um a um.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Cinco fichas são necessárias para cada jogo.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>São usadas 52 cartas de baralho, excluindo os coringas.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Escolha cinco cartas das três na mesa e', UNDEF(0x0), INT(10), UNDEF(0x0), 'das três na mão. A mão mais alta vencerá.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>As cartas podem ser trocadas apenas uma vez, e a partida', UNDEF(0x0), INT(10), UNDEF(0x0), 'começará quando o jogador escolher quais cartas', UNDEF(0x0), INT(10), UNDEF(0x0), '<C1>manter e selecionar TROCAR.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Se o jogador vencer, ele pode sair com o prêmio', UNDEF(0x0), INT(10), UNDEF(0x0), 'em dinheiro ou pode continuar jogando.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Quanto mais estrelas de vitória receber, maior será a', UNDEF(0x0), INT(10), UNDEF(0x0), 'recompensa.', UNDEF(0x0), INT(10), UNDEF(0x0), 'Obtenha sete estrelas para ganhar o prêmio máximo.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Ao selecionar AUMENTAR antes da partida, dez fichas', UNDEF(0x0), INT(10), UNDEF(0x0), 'serão consumidas, e uma estrela adicional pode ser', UNDEF(0x0), INT(10), UNDEF(0x0), '<C1>ganha após a vitória.', UNDEF(0x0), INT(22), UNDEF(0x0)],
    )

    add_struct(
	id = 2,
	nb_sth1 = 0x0,
	array2 = [],
    )

    add_struct(
	id = -1,
	nb_sth1 = 0x3,
	array2 = [INT(5), UNDEF(0x0), INT(8), UNDEF(0x0), INT(65535), UNDEF(0x0), '<C1>Ao selecionar DESISTIR antes da partida, dez fichas', UNDEF(0x0), INT(10), UNDEF(0x0), 'serão consumidas, e as cartas na mesa e na', UNDEF(0x0), INT(10), UNDEF(0x0), '<C1>mão serão redistribuídas. Isso só pode ser feito uma vez.', UNDEF(0x0), INT(22), UNDEF(0x0)],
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

#Instructions Poker_Help

    Command("Cmd_text_08", [INT(65535), '<C1>Guia de Pôquer', INT(22)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    Command("Cmd_text_08", [INT(65535), '<C1>O jogador joga contra o dealer um a um.', INT(10), 'Cinco fichas são necessárias para cada jogo.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>São usadas 52 cartas de baralho, excluindo os coringas.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Escolha cinco cartas das três na mesa e', INT(10), 'das três na mão. A mão mais alta vencerá.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>As cartas podem ser trocadas apenas uma vez, e a partida', INT(10), 'começará quando o jogador escolher quais cartas', INT(10), '<C1>manter e selecionar TROCAR.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Se o jogador vencer, ele pode sair com o prêmio', INT(10), 'em dinheiro ou pode continuar jogando.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Quanto mais estrelas de vitória receber, maior será a', INT(10), 'recompensa.', INT(10), 'Obtenha sete estrelas para ganhar o prêmio máximo.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Ao selecionar AUMENTAR antes da partida, dez fichas', INT(10), 'serão consumidas, e uma estrela adicional pode ser', INT(10), '<C1>ganha após a vitória.', INT(22)])
    CallFunction("wait_prompt", [])
    Command("Cmd_text_08", [INT(65535), '<C1>Ao selecionar DESISTIR antes da partida, dez fichas', INT(10), 'serão consumidas, e as cartas na mesa e na', INT(10), '<C1>mão serão redistribuídas. Isso só pode ser feito uma vez.', INT(22)])
    CallFunction("wait_prompt", [])
    CallFunction("mes_close_wait", [INT(65535)])
    AssignVar("VAR_0", UNDEF(0x0))
    SAVERESULT(0)
    Return()

    compile()

script()