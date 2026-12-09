Launch guide:

![image](https://github.com/user-attachments/assets/Widget.png)

Run next command:

To set up virtual enviornment, run:

```-
python3 -m venv .venv
source .venv/bin/activate
```

In the future, use ```venv.sh``` bash script.
run ```chmod +x ./venv.sh -> source ./venv.sh```

To install dependencies:

```-
python -m pip install -e ".[dev]"
```

To run application:

```-
python main.py
```
