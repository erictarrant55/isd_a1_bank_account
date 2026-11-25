"""Defines the ClientTransactionDialog class."""
from PySide6.QtCore import Slot
from PySide6.QtWidgets import QMessageBox, QTableWidgetItem
from ui.base.transaction_dialog import TransactionDialog

from ui.base.main_window import MainWindow
from account.account_status import AccountStatus
from account.client import Client
from account.bank_account import BankAccount

class ClientTransactionDialog(TransactionDialog):

    def __init__(self, account: BankAccount):
        """Initialize the Account Details window."""
        super().__init__()
        self.setWindowTitle("Yarrow-Mullein Bank :: Account Details")
        self.__account = account
        self.__initialize_widgets()

    def __initialize_widgets(self) -> None:
        """Init the widgets in the window."""
        self._account_number_label.setText(str(self.__account.account_number))
        self._current_balance_label.setText(f"${self.__account.balance:,.2f}")
        self._amount_line_edit.setPlaceholderText("Amount")
        self._transaction_error_label.clear()

        self._process_transaction_button.setDefault(True)
        self._process_transaction_button.clicked.connect(self.__on_process_transaction_clicked)

    @Slot()
    def __on_process_transaction_button(self) -> None:

        if self.transaction_type_combobox.currentIndex() == -1:
            self.transaction_error_label.setText("Please choose a transaction type.")
            return
        try:
            amount = float(self.amount_line_edit.text())
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")
        except ValueError:
            self.transaction_error_label.setText("Please enter a valid amount.")
            return
        self._transaction_error_label.clear
        transaction_type = self.transaction_type_combobox.currentText()
        formatted_amount = f"${amount:,.2f}"