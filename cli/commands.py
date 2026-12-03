from abc import ABC, abstractmethod
import random

from banking_data.bank import Bank


def _random_amount() -> float:
    return round(random.uniform(1, 30), 2)


class Command(ABC):
    label: str

    @abstractmethod
    def execute(self, bank: Bank) -> None:
        pass


class CreateAccount(Command):
    label: str = 'Create Account'

    def execute(self, bank: Bank) -> None:
        owner = input('New account owner name: ')
        bank.create_account(owner)


class ShowAccountsDict(Command):
    label: str = 'Show Accounts in dictionary format'

    def execute(self, bank: Bank) -> None:
        bank.show_accounts_dict()


class ShowAccountsNormal(Command):
    label: str = 'Show Accounts in regular format'

    def execute(self, bank: Bank) -> None:
        bank.show_accounts_normal()


class ShowAccountHistory(Command):
    label: str = 'Show Account history'

    def execute(self, bank: Bank) -> None:
        index = int(input('Account index: '))
        bank.show_account_history(index)


class DepositMoney(Command):
    label: str = 'Deposit Money'

    def execute(self, bank: Bank) -> None:
        index = int(input('Account index: '))
        amount = float(input('Amount: '))
        bank.add_money(index, amount)


class AutoDepositMoney(Command):
    label: str = 'Deposit Money'

    def execute(self, bank: Bank) -> None:
        bank.add_money(random.randint(0, len(bank.account_list)), _random_amount())


class DeleteAccount(Command):
    label: str = 'Delete Account'

    def execute(self, bank: Bank) -> None:
        index = int(input('Account index: '))
        bank.delete_account(index)


class WithdrawMoney(Command):
    label: str = 'Withdraw Money'

    def execute(self, bank: Bank) -> None:
        index = int(input('Account index: '))
        amount = float(input('Amount: '))
        bank.remove_money(index, amount)


class AutoWithdrawMoney(Command):
    label: str = 'Withdraw Money'

    def execute(self, bank: Bank) -> None:
        bank.remove_money(random.randint(0, len(bank.account_list)), _random_amount())


class TransferToSavings(Command):
    label: str = 'Transfer To Savings'

    def execute(self, bank: Bank) -> None:
        index = int(input('Account index: '))
        amount = float(input('Amount: '))
        bank.transfer_to_savings(index, amount)


class AutoTransferToSavings(Command):
    label: str = 'Transfer To Savings'

    def execute(self, bank: Bank) -> None:
        bank.transfer_to_savings(random.randint(0, len(bank.account_list)), _random_amount())


class SendMoney(Command):
    label: str = 'Send Money'

    def execute(self, bank: Bank) -> None:
        from_index = int(input('From account index: '))
        to_index = int(input('To account index: '))
        amount = float(input('Amount: '))
        bank.send_money(from_index, to_index, amount)


class AutoSendMoney(Command):
    label: str = 'Send Money'

    def execute(self, bank: Bank) -> None:
        bank.send_money(random.randint(0, len(bank.account_list)), random.randint(0, len(bank.account_list)),
                        _random_amount())
