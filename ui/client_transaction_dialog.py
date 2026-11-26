"""Defines the ClientTransactionDialog class."""
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from decimal import Decimal
from account.bank_account import BankAccount
from ui.base.transaction_dialog import TransactionDialog


class ClientTransactionDialog(TransactionDialog):
    """Represents a dialog window for processing a deposit or withdrawal on a client's bank account."""
    def __init__(self, account: BankAccount):
        """Initialize the Account Details window.
        
        Args:
            account (BankAccount): The bank account the transaction will be applied to.
        """
        super().__init__()
        self.setWindowTitle("Yarrow-Mullein Bank :: Account Transaction")
        self.__account = account
        self.__initialize_widgets()

    def __initialize_widgets(self) -> None:
        """Initializes the widgets in the window.

        Displays the account number as well as the current balance, this 
        then clears the transaction type selection and error message, and connects 
        the process transaction button to its click handler.
        """
        self._account_number_label.setText(str(self.__account.account_id))
        self._current_balance_label.setText(f"${self.__account.balance:,.2f}")
        self._transaction_type_combobox.setCurrentIndex(-1)
        self._amount_line_edit.setPlaceholderText("Amount")
        self._transaction_error_label.clear()
        self._transaction_type_combobox.setFocus()
        self._process_transaction_button.setDefault(True)
        self._process_transaction_button.clicked.connect(self.__on_process_transaction_button)
        self._amount_line_edit.clear()

    @Slot()
    def __on_process_transaction_button(self) -> None:
        """This function handles the click of the process transaction button.

        Validates that a transaction type is selected and that the amount is a
        positive number, it will display an error message if the checks fail. If
        the input is valid, it will ask the user to confirm the transaction:

            Yes: this applies the deposit or withdrawal to the account and closes the
            dialog. If the transaction fails, an error will be raised and the
            dialog closes with a result code of 1.
            No: closes the dialog without processing the transaction.
            Cancel: leaves the dialog open so the user can make changes.
        """
        if self._transaction_type_combobox.currentIndex() == -1:
            self._transaction_error_label.setText("Please choose a transaction type.")
            return
        try:
            amount = Decimal(self._amount_line_edit.text())
            if amount <= 0:
                raise ValueError
        except ValueError:
            self._transaction_error_label.setText("Please enter a valid amount.")
            return
        self._transaction_error_label.clear()
        transaction_type = self._transaction_type_combobox.currentText()
        amount_formatted = f"${amount:,.2f}"

        # Confirmation for message box
        confirm_msg_box = QMessageBox(self)
        confirm_msg_box.setWindowTitle("Process Transaction")
        confirm_msg_box.setIcon(QMessageBox.Icon.Question)
        confirm_msg_box.setText(f"{transaction_type} {amount_formatted}\nComplete this transaction?")
        
        confirm_msg_box.setStandardButtons(
            QMessageBox.StandardButton.Yes| QMessageBox.StandardButton.No| QMessageBox.StandardButton.Cancel)
        confirm_msg_box.setDefaultButton(QMessageBox.StandardButton.Cancel)

        msg_reply = confirm_msg_box.exec()

        if msg_reply == QMessageBox.StandardButton.Cancel:
            return
        elif msg_reply == QMessageBox.StandardButton.No:
            self.done(0)
        elif msg_reply == QMessageBox.StandardButton.Yes:
            try:
                if transaction_type.lower() == "deposit":
                    self.__account.deposit(amount)
                elif transaction_type.lower() == "withdraw":
                    self.__account.withdraw(amount)

                self.done(0)
            except Exception:
                QMessageBox.critical(
                    self,
                    "Transaction Error!",
                    "An error occurred while processing the transaction.",
                )
                self.done(1)


class AboutDialog(QDialog):
    """Represents a dialog window displaying information about the application."""

    def __init__(self):
        """Initializes a new instance of the AboutDialog class.

        Builds the design of the AboutDialog that is centered and has a
        vertically stacked layout. It as well shows the author, email of author
        and the version.
        """
        super().__init__()

        self.setWindowTitle("About Yarrow-Mullein Bank")
        layout = QVBoxLayout()

        app_name_label = QLabel("Yarrow-Mullein Bank")
        app_name_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        app_name_label.setStyleSheet("font-size: 20pt;")

        version_label = QLabel("Version 1.0.0")
        version_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        author_label = QLabel("Author: Eric Tarrant")
        author_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        email_label = QLabel("Email: etarrant@rrc.ca")
        email_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        layout.addWidget(app_name_label)
        layout.addWidget(version_label)
        layout.addWidget(author_label)
        layout.addWidget(email_label)

        self.setLayout(layout)

