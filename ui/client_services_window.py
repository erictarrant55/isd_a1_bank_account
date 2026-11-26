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
from decimal import Decimal

class ClientServicesWindow(MainWindow):
    """Represents the main window manage accounts of clients."""

    def __init__(self):
        """Initializes a new instance of the ClientServicesWindow class.

        Sets the window title, initializes the widgets and loads the client data.
        """
        super().__init__()
        
        self.__clients = self.load_client_data()
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
        self.__initialize_widgets()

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
        inactive = str(AccountStatus.INACTIVE.value)
        active = str(AccountStatus.ACTIVE.value)
        suspended = str(AccountStatus.SUSPENDED.value)
        closed = str(AccountStatus.CLOSED.value)

        return [
        ["1001", "Eric", "Tarrant", "erictarrant@gmail.com", [
            ["10001", "1001", "100.00", active],
            ["10002", "1001", "500.00", inactive],
        ]],
        ["1002", "Oliver", "Sykes", "oliversykes@gmail.com", [
            ["10003", "1002", "500.00", active],
        ]],
        ["1003", "Corey", "Taylor", "coreytaylor@gmail.com", [
            ["10004", "1003", "1500.00", active],
            ["10005", "1003", "750.00", suspended],
        ]],
        ["1004", "Viggo", "Bjorck", "viggo@email.com", [
            ["10006", "1004", "2300.00", active],
            ["10007", "1004", "200.00", closed],
        ]],
            ]

    def __reset_ui(self) -> None:
        """Resets the window to the original state
        
        Clears client number, error messages, any client details as well as
        the account table and lastly disables the search button.
        """
        self._client_number_line_edit.clear()
        self._search_error_label.clear()
        self._search_error_label.hide()
        self._name_label.clear()
        self._email_label.clear()
        self._account_table.setRowCount(0)
        self._search_button.setEnabled(True)
        self._client_number_line_edit.setFocus()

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
        """Changes to the client number input.

        Clears all search error message and then enables the search button only
        when the input is not blank.
        """
        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.hide()
        self._account_table.setRowCount(0)
        self._search_button.setEnabled(True)
        self._client_number_line_edit.setFocus()
        
    @Slot()
    def __on_search_button_clicked(self) -> None:
        """Handles the click of the search button.

        This function looks up the client matching the entered client number. If found,
        it will display the client's name, email, and accounts in the account table.
        If it does not display one of those options, it will show an error message.
        """
        self._client_number_line_edit.setFocus()
        self._client_number_line_edit.selectAll()

        client_id = self._client_number_line_edit.text().strip()

        self._account_table.setRowCount(0)
        self._name_label.clear()
        self._email_label.clear()
        self._search_error_label.clear()
        self._search_error_label.hide()

        for client in self.__clients:
            if client[0] == client_id:

                self._name_label.setText(f"{client[1]} {client[2]}")
                self._email_label.setText(client[3])

                for account in client[4]:
                    row = self._account_table.rowCount()
                    self._account_table.insertRow(row)

                    self._account_table.setItem(row, 0, QTableWidgetItem(account[0]))
                    self._account_table.setItem(row, 1, QTableWidgetItem(f"${float(account[2]):,.2f}"))
                    self._account_table.setItem(row, 2, QTableWidgetItem(
                            AccountStatus(int(account[3])).name))
                self._search_button.setEnabled(False)
                return
        self._search_error_label.setText("Client not found")
        self._search_error_label.show()

    @Slot(int, int)
    def __on_account_selected(self, row: int, column: int) -> None:
        """Handles the double-click of a cell in the account table.

        Opens the transaction dialog for the account in the selected row. If the
        dialog closes with the result code of 0, the stored account balance and
        the balance shown in the table are updated.

        Args:
            row (int): The row of the cell that was double-clicked.
            column (int): The column of the cell that was double-clicked.
        """
        item = self._account_table.item(row, 0)
        if item is None:
            return

        account_id = item.text()
        client_id = self._client_number_line_edit.text().strip()

        for client in self.__clients:
            if client[0] == client_id:
                for account_data in client[4]:
                    if account_data[0] == account_id:
                        status = AccountStatus(int(account_data[3]))

                        if status != AccountStatus.ACTIVE:
                            return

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

    