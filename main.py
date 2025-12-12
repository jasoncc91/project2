from television import Television  # import statement needed to gain access to Television class
from PyQt6 import QtWidgets
from controller import*
import sys


def main():
  """Main function for Television"""

  app = QtWidgets.QApplication(sys.argv)
  window = Remote()
  window.show()
  sys.exit(app.exec())

if __name__ == '__main__':
    main()
