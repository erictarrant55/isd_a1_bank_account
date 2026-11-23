"""Defines the ClientTransactionDialog class."""
from ui.base.transaction_dialog.TransactionDialog import TransactionDialog


class ClientTransactionDialog(TransactionDialog):
    def __init__(self):
        
        super().__init__()
 
        self.setWindowTitle("Yarrow-Mullein Bank :: Client Services")
                
        self.__initialize_widgets()
    
    def __initialize_widgets(self) -> None:

        pass