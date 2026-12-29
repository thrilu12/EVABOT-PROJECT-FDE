from app.repositories.policy_repository import PolicyRepository


class PolicyService:
    def __init__(self, db):
        self.repository = PolicyRepository(db)

    def get_all_policies(
        self,
        skip=0,
        limit=10,
        country=None
    ):
        policies, total = self.repository.get_all(
            skip=skip,
            limit=limit,
            country=country
        )

        policy_list = []

        for policy in policies:
            policy_list.append({
                "policy_id": policy.policy_id,
                "policy_name": policy.policy_name,
                "policy_description": policy.policy_description,
                "version": policy.version,
                "effective_from": policy.effective_from,
                "countries": [
                    item.country.country_name
                    for item in policy.countries
                ]
            })

        return {
            "total": total,
            "skip": skip,
            "limit": limit,
            "policies": policy_list
        }
    def get_policy_by_id(self, policy_id: int):
        policy = self.repository.get_by_id(policy_id)

        if not policy:
            return None

        return {
            "policy_id": policy.policy_id,
            "policy_name": policy.policy_name,
            "policy_description": policy.policy_description,
            "version": policy.version,
            "effective_from": policy.effective_from,
            "countries": [
                item.country.country_name
                for item in policy.countries
            ]
        }