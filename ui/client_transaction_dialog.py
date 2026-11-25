"""Defines the ClientTransactionDialog class."""
from PySide6.QtCore import Qt, Slot
from PySide6.QtWidgets import (
    QDialog,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
)

from account.bank_account import BankAccount
from ui.base.transaction_dialog import TransactionDialog


class ClientTransactionDialog(TransactionDialog):

    def __init__(self, account: BankAccount):
        """Initialize the Account Details window."""
        super().__init__()
        self.setWindowTitle("Yarrow-Mullein Bank :: Account Details")
        self.__account = account
        self.__initialize_widgets()

    def __initialize_widgets(self) -> None:
        """Init the widgets in the window."""
        self._account_number_label.setText(str(self.__account.account_id))
        self._current_balance_label.setText(f"${self.__account.balance:,.2f}")
        self._transaction_type_combobox.setCurrentIndex(-1)
        self._amount_line_edit.setPlaceholderText("Amount")
        self._transaction_error_label.clear()

        self._process_transaction_button.setDefault(True)
        self._process_transaction_button.clicked.connect(self.__on_process_transaction_button)

    @Slot()
    def __on_process_transaction_button(self) -> None:
        if self._transaction_type_combobox.currentIndex() == -1:
            self._transaction_error_label.setText("Please choose a transaction type.")
            return
        try:
            amount = float(self._amount_line_edit.text())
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
        """Initializes a new instance of the AboutDialog class."""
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

