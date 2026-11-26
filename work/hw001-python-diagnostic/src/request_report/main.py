def count_successful(status_codes: list[int]) -> int:
    count = 0
    for status_code in status_codes:
        if 200 <= status_code < 300:
            count += 1
    return count


def main() -> None:
    status_codes: list[int] = [201, 200, 404, 202, 500, 200, 422, 200]
    success_count = count_successful(status_codes)
    print(success_count)


if __name__ == "__main__":
    main()
