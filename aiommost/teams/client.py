import niquests as ni
import pydantic_core as pc

from aiommost import errors
from aiommost.teams.schemas import Team, TeamTypes


class TeamClient:
    def __init__(self, session: ni.AsyncSession) -> None:
        self.session = session

    async def create(self, name: str, display_name: str, team_type: TeamTypes) -> Team:
        """Create public or private team."""
        url = "/teams"
        request = {
            "name": name,
            "display_name": display_name,
            "type": team_type.value,
        }

        response = await self.session.post(url, data=pc.to_json(request))
        errors.validate(response)
        if not response.content:
            raise errors.ClientError

        team = pc.from_json(response.content)
        return Team(**team)
