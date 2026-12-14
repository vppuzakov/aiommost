# aiommost

Asyncio Mattermost client. Useful to write bots.

## Usage

```python
from aiommost import MattermostClient

client = MattermostClient(host, token)

# create direct channel
user = await client.users.get_by_username('someuser')
channel = await client.channels.direct(user.uid, user.uid)
```

## Contributing Guide

Main dependencies:

- `niquests`
- `pydantic`

Developer dependencies:

- `mypy`
- `zuban`
- `ruff`
- `pytest`

Install dependencies:

```bash
make dev.activate env=dev
```

Before push:

```bash
$ make lint && make test
...
```
