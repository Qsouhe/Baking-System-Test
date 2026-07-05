import customtkinter as ctk

from core.bank import Bank
from ui.components.modal import show_alert, show_confirm
from ui.components.sidebar import SidebarNav
from ui.theme import (
    APP_TITLE,
    BG,
    PADDING,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
    apply_theme,
    init_fonts,
)
from ui.views.account_card_view import AccountCardView
from ui.views.create_account_view import CreateAccountView
from ui.views.home_view import HomeView
from ui.views.login_view import LoginView
from ui.views.operations_view import OperationsView
from ui.views.overview_view import OverviewView
from ui.views.profile_movements_view import ProfileMovementsView
from ui.views.support_view import SupportView


class BankingApp(ctk.CTk):
    def __init__(self):
        apply_theme()
        super().__init__()
        init_fonts()

        self.bank = Bank()
        self.current_client = None
        self.current_view = None
        self.session_movements: list[dict] = []
        self._active_nav = "layout-dashboard"
        self._session_mode = False

        self.title(APP_TITLE)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.minsize(900, 600)
        self.configure(fg_color=BG)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = SidebarNav(self, self)
        self.content_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.content_frame.grid(row=0, column=0, sticky="nsew", padx=PADDING, pady=PADDING)
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)

        self.show_home()

    def _clear_content(self):
        if self.current_view is not None:
            self.current_view.destroy()
            self.current_view = None

    def _mount_view(self, view_class, **kwargs):
        self._clear_content()
        self.current_view = view_class(self.content_frame, self, **kwargs)
        self.current_view.grid(row=0, column=0, sticky="nsew")
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)

    def _enter_guest_mode(self):
        self._session_mode = False
        self.current_client = None
        self.session_movements = []
        self.sidebar.grid_remove()
        self.content_frame.grid(row=0, column=0, sticky="nsew", padx=PADDING, pady=PADDING)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=0)

    def _enter_session_mode(self, client):
        self._session_mode = True
        self.current_client = client
        self.session_movements = []
        self.sidebar.update_client_name(client.account["name"])
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.content_frame.grid(row=0, column=1, sticky="nsew", padx=PADDING, pady=PADDING)

    def _set_guest_view(self, view_class, **kwargs):
        self._enter_guest_mode()
        self._mount_view(view_class, **kwargs)

    def _set_session_view(self, view_class, nav_key: str, **kwargs):
        if not self._session_mode or self.current_client is None:
            return
        self._active_nav = nav_key
        kwargs.setdefault("client", self.current_client)
        self._mount_view(view_class, **kwargs)
        self.sidebar.set_active(nav_key)

    def add_movement(self, movement_type: str, amount: int, message: str, success: bool):
        balance = self.current_client.get_balance() if self.current_client else 0
        self.session_movements.insert(
            0,
            {
                "type": movement_type,
                "amount": amount,
                "message": message,
                "success": success,
                "balance": balance,
            },
        )

    def show_home(self):
        self._set_guest_view(HomeView)

    def show_create_account(self):
        self._set_guest_view(CreateAccountView)

    def show_login(self):
        self._set_guest_view(LoginView)

    def enter_session(self, client):
        self._enter_session_mode(client)
        self.show_overview()

    def show_overview(self):
        self._set_session_view(OverviewView, "layout-dashboard")

    def show_operations(self):
        self._set_session_view(OperationsView, "arrow-left-right")

    def show_account_card(self):
        self._set_session_view(AccountCardView, "wallet")

    def show_profile_movements(self):
        self._set_session_view(ProfileMovementsView, "user")

    def show_support(self):
        self._set_session_view(SupportView, "help-circle")

    def logout(self):
        if show_confirm(
            self,
            "Cerrar sesión",
            "¿Estás seguro de que deseas cerrar sesión?\nPerderás el historial de movimientos de esta sesión.",
            confirm_text="Cerrar sesión",
            cancel_text="Cancelar",
            danger=True,
        ):
            self.show_home()
            show_alert(self, "Sesión cerrada", "Gracias por visitarnos.", kind="success")

    def confirm_exit(self):
        if show_confirm(
            self,
            "Salir de la aplicación",
            "¿Deseas cerrar la aplicación?",
            confirm_text="Salir",
            cancel_text="Cancelar",
        ):
            self.destroy()
