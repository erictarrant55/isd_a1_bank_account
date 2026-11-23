"""Defines the ClientServicesWindow class."""

__author__ = "Eric Tarrant"
__version__ = "1.0.0"
from ui.base.main_window import MainWindow
from ui.base.transaction_dialog import TransactionDialog
from account.account_status import AccountStatus
from account.client import Client
from account.bank_account import BankAccount
class ClientServicesWindow(MainWindow):

    def __init__(self):
        
        super().__init__()
 
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
                
        self.__clients = [] 


        self.__initialize_widgets()
    
    def __initialize_widgets(self) -> None:
        """Init the widgets in the window."""
        self._client_number_line_edit.setPlaceholderText("Client Number")

        self._search_button.setDefault(True)

        self._client_number_line_edit.setPlaceholderText("Client Number")
        self._search_button.setDefault(True)

        
        self._exit_action.triggered.connect(self.__on_exit_triggered)
        self._clear_action.triggered.connect(self.__on_clear_triggered)
        self._about_action.triggered.connect(self.__on_about_triggered)

        
        self._client_number_line_edit.textChanged.connect(self.__on_input_changed)
        self._search_button.clicked.connect(self.__on_search_button_clicked)
        self._account_table.cellDoubleClicked.connect(self.__on_account_selected)

        self.__reset_ui()

    def load_client_data(self) -> list:
        # first try doing this below:
        # clients = self.get_clients()
        # has_four_clients = len(clients) == 4
        # has_single_account = any(len(client.accounts) == 1 for client in clients)
        # has_more_than_one_account = any(len(client.accounts) >= 1 for client in clients)
        # has_one_active_account = any(account.status == AccountStatus.ACTIVE
        
        
        """
        Returns a list of all clients and their accounts.

        list[list[str, str, str, str, list[list[str, str, str, str], ]], ]
        client:  ["client id", "first name", "last name", "email", [accounts]]
        account: ["account id", "client id", "balance", "status"]
        """
        active = str(AccountStatus.ACTIVE.value)

        every_status = [
            [str(1000 + index), "1001", f"{100 * (index + 1):.2f}", str(status.value)]
            for index, status in enumerate(AccountStatus)
        ]

        return ["1001", "Eric", "Tarrant", "erictarrant@gmail.com", [
        ["1001", "1001", "100.00", active],
        ]], ["1002", "Oli", "Sykes", "oliversykes@gmail.com", [
        ["1002", "1002", "500.00", active],
        ]], ["1003", "Corey", "Taylor", "coreytaylor@gmail.com", [
        ["1003", "1003", "1500.00", active],
        ]], ["1002", "Oli", "Sykes", "oliversykes@gmail.com", [
        ["1002", "1002", "500.00", active],
        ]]
        

    def __reset_ui(self) -> None:
        self._client_number_line_edit.clear()
        self._search_error_label.setText("")
        self._name_label.setText("")
        self._email_label.setText("")
        self._account_table.setRowCount(0)

    def __on_exit_triggered(self) -> None:
        self.close()

    def __on_clear_triggered(self) -> None:
        self.__reset_ui()

    def __on_about_triggered(self) -> None:
        
        pass

    def __on_input_changed(self) -> None:
        pass

    def __on_search_button_clicked(self) -> None:
        pass

    def __on_account_selected(self, row: int, column: int) -> None:
        pass




