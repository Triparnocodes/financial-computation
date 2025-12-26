class ArithmeticAgent:
    def run(self, data: dict) -> dict:
        operation = data.get("operation")
        a = data.get("a")
        b = data.get("b")

        if operation == "add":
            result = a + b

        elif operation == "subtract":
            result = a - b

        elif operation == "divide":
            if b == 0:
                return {
                    "status": "fail",
                    "agent": "ArithmeticAgent",
                    "reason": "Division by zero"
                }
            result = a / b

        else:
            return {
                "status": "fail",
                "agent": "ArithmeticAgent",
                "reason": "Invalid operation"
            }

        return {
            "value": result,
            "agent": "ArithmeticAgent",
            "status": "success"
        }


class PercentageAgent:
    def run(self, data: dict) -> dict:
        value = data.get("value")
        percentage = data.get("percentage")

        result = (percentage / 100) * value

        return {
            "value": result,
            "agent": "PercentageAgent",
            "status": "success"
        }


class AuditAgent:
    def run(self, data: dict) -> dict:
        value = data.get("value")

        if value is None:
            return {
                "status": "fail",
                "agent": "AuditAgent",
                "reason": "Missing value"
            }

        if value < 0:
            return {
                "status": "fail",
                "agent": "AuditAgent",
                "reason": "Negative value detected"
            }

        print(f"[AUDIT] Value validated: {value}")

        return {
            "value": value,
            "agent": "AuditAgent",
            "status": "success"
        }

if __name__ == "__main__":
    print("=== Step 1: Agent Testing with User Input ===")

    value = float(input("Enter base value: "))
    percentage = float(input("Enter percentage: "))

    percentage_agent = PercentageAgent()
    arithmetic_agent = ArithmeticAgent()
    audit_agent = AuditAgent()

    # Step 1: Percentage calculation
    percent_result = percentage_agent.run({
        "value": value,
        "percentage": percentage
    })
    print("PercentageAgent Output:", percent_result)

    # Step 2: Add percentage to original value
    arithmetic_result = arithmetic_agent.run({
        "operation": "add",
        "a": value,
        "b": percent_result["value"]
    })
    print("ArithmeticAgent Output:", arithmetic_result)

    # Step 3: Audit
    audit_result = audit_agent.run(arithmetic_result)
    print("AuditAgent Output:", audit_result)
