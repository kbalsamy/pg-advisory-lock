
# enable py-env
source ./py-env/bin/activate
# run the main program 10 times as concurrency
python main.py &
python main.py &
python main.py &
python main.py &
python main.py &
python main.py &
python main.py &
python main.py &
python main.py &
python main.py &
# wait for all to finish
wait
# disable py-env
deactivate
