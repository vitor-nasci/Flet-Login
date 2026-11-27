import flet as ft


async def main(page: ft.Page):

    def route_change(e):
        page.views.clear()

        #             
        # LOGIN VIEW 
        #

        async def abrir_home(e):
            await page.push_route("/Home")

        if page.route == "/Login":
            img = ft.Image(
                    src="icon.png", 
                    width=100, 
                    height=100,
                    margin=ft.Margin.only(top=80, bottom=30)
                )

            txt_login = ft.TextField()
            txt_senha = ft.TextField(password=True, can_reveal_password=True,)

            async def validar_login(e):
                if txt_login.value != "":
                    await page.push_route("/home")
                else:
                    page.show_dialog(msg)

            bt_entrar = ft.Button(
                content="ENTRAR",
                margin=ft.Margin.only(top=30),
                on_click=validar_login
            )

            def fechar_alerta(e):
                msg.open = False
                
            msg = ft.AlertDialog(
                    title=ft.Text("Mensagem do sistema"),
                    content=ft.Text("Para continuar, digite login e senha válidos!"),
                    actions=[ft.TextButton("OK", on_click=fechar_alerta)],
                    open=True,
            )
            page.views.append(
                ft.View(
                    route="/login",
                    horizontal_alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        img,
                        txt_login,
                        txt_senha,
                        bt_entrar
                    ]
                )
            )

        else:
            #
            # HOME VIEW
            #
            async def ir_para_login(e):
                await page.push_route("/Login")

            page.views.append(
                ft.View(
                    route="/Home",
                    controls=[
                        ft.Text("Tela Home"),
                        ft.Button(
                            content="Ir para Login",
                            on_click= ir_para_login
                            )
                    
                    ]
                )
            )

        page.update()

    page.on_route_change = route_change

    route_change(None)
    

if __name__ == "__main__":
    ft.run(main)


