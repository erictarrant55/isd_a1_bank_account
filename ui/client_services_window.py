"""Defines the ClientServicesWindow class."""

__author__ = "Eric Tarrant"
__version__ = "1.0.0"

from PySide6.QtCore import Slot, Qt
from PySide6.QtWidgets import QMessageBox, QTableWidgetItem
from ui.client_transaction_dialog import ClientTransactionDialog, AboutDialog
from ui.base.main_window import MainWindow
from ui.base.transaction_dialog import TransactionDialog
from account.account_status import AccountStatus
from account.client import Client
from account.bank_account import BankAccount

class ClientServicesWindow(MainWindow):
    """Represents the main window manage accounts of clients."""

    def __init__(self):
        """Initializes a new instance of the ClientServicesWindow class.

        Sets the window title, initializes the widgets and loads the client data.
        """
        super().__init__()
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
        self.__initialize_widgets()
        self.__clients = self.load_client_data()

    def __initialize_widgets(self) -> None:
        """Initializes the widgets in the window.
        
        This function creates placeholder text, connects the menu actions, input field,
        search button, and account table to their handlers, and as well
        resets the window to its default state.
        """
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
        """
        Returns a list of all clients and their accounts.

        list[list[str, str, str, str, list[list[str, str, str, str], ]], ]
        client:  ["client id", "first name", "last name", "email", [accounts]]
        account: ["account id", "client id", "balance", "status"]
        
        Returns:
            list: The client records, each containing the client's details and
                a list of that client's accounts.
        """
        active = str(AccountStatus.ACTIVE.value)

        return [
            ["1001", "Eric", "Tarrant", "erictarrant@gmail.com", [
                ["10001", "1001", "100.00", active],
            ]],
            ["1002", "Oliver", "Sykes", "oliversykes@gmail.com", [
                ["10002", "1002", "500.00", active],
            ]],
            ["1003", "Corey", "Taylor", "coreytaylor@gmail.com", [
                ["10003", "1003", "1500.00", active],
            ]],
            ["1004", "Viggo", "Bjorck", "nhlcalderwinner2027@gmail.com", [
                ["10004", "1004", "2300.00", active],
            ]],
        ]

    def __reset_ui(self) -> None:
        """Resets the window to the original state
        
        Clears client number, error messages, any client details as well as
        the account table and lastly disables the search button.
        """
        
        self._client_number_line_edit.clear()
        self._search_error_label.setText("")
        self._name_label.setText("")
        self._email_label.setText("")
        self._account_table.setRowCount(0)
        self._search_button.setEnabled(False)

    @Slot()
    def __on_exit_triggered(self) -> None:
        """Handles the Exit action by closing the window."""
        self.close()

    @Slot()
    def __on_clear_triggered(self) -> None:
        """Handles the Clear action by resetting the window to its default state."""    
        self.__reset_ui()

    @Slot()
    def __on_about_triggered(self) -> None:
        """Handles the About action by displaying the About dialog."""
        dialog = AboutDialog()
        dialog.exec()
    
    @Slot()
    def __on_input_changed(self) -> None:
        self._search_error_label.setText("")
        client_number_is_valid = self._client_number_line_edit.text().strip() != ""
        self._search_button.setEnabled(client_number_is_valid)

    @Slot()
    def __on_search_button_clicked(self) -> None:
        client_id = self._client_number_line_edit.text().strip()
        self._account_table.setRowCount(0)
        self._name_label.setText("")
        self._email_label.setText("")
        self._search_error_label.setText("")

        for client in self.__clients:
            if client[0] == client_id:
                self._name_label.setText(f"{client[1]} {client[2]}")
                self._email_label.setText(client[3])

                for account in client[4]:
                    row = self._account_table.rowCount()
                    self._account_table.insertRow(row)
                    self._account_table.setItem(row, 0, QTableWidgetItem(account[0]))
                    self._account_table.setItem(row, 1, QTableWidgetItem(f"${account[2]}"))
                    self._account_table.setItem(row, 2, QTableWidgetItem(account[3]))
                return

        self._search_error_label.setText(f"Client number {client_id} not found.")


    
    @Slot(int, int)
    def __on_account_selected(self, row: int, column: int) -> None:
        item = self._account_table.item(row, 0)
        if item is None:
            return

        account_id = item.text()
        client_id = self._client_number_line_edit.text().strip()

        for client in self.__clients:
            if client[0] == client_id:
                for account_data in client[4]:
                    if account_data[0] == account_id:
                        account = BankAccount(
                            int(account_data[0]),
                            int(account_data[1]),
                            float(account_data[2]),
                        )
                        dialog = ClientTransactionDialog(account)
                        if dialog.exec() == 0:
                            account_data[2] = f"{account.balance:.2f}"
                            self._account_table.setItem(
                                row, 1, QTableWidgetItem(f"${account.balance:.2f}")
                            )
                        return

    