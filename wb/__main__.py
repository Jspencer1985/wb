import argparse

parser = argparse.ArgumentParser()
parser.add_argument("command", help="echo the string you use here")
args = parser.parse_args()
command = args.command

if command == 'add':
    print('add')

print(args.command)