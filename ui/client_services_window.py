"""Defines the ClientServicesWindow class."""

__author__ = "Eric Tarrant"
__version__ = "1.0.0"
from ui.base.main_window import MainWindow
from ui.base.transaction_dialog import TransactionDialog
class ClientServicesWindow(MainWindow):

    def __init__(self):
        
        super().__init__()
 
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
        
        # self.__initialize_menu_bar()
        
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




