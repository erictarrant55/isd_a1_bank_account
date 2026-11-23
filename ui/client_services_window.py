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

    def load_client_data(self) -> List:
        clients = self.get_clients()
        has_four_clients = len(clients) == 4
        has_single_account = any(len(client.accounts) == 1 for client in clients)
        has_more_than_one_account = any(len(client.accounts) >= 1 for client in clients)
        has_one_active_account = any(account.status == AccountStatus.ACTIVE
        
        for client in clients
        for account in client.accounts)
        present_statuses = {account.status for account in Account}
        account_in_the_list_have_every_account_status = set(AccountStatus).issubset(
        present_statuses)
        
        for client in data:
            client_id, first_name, last_name, email, accounts = client
        print(f"Client: {first_name} {last_name} ({client_id}) - {email}")

        
        
        return clients       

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




