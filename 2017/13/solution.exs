input = IO.read(:stdio, :eof)

defmodule Solution do
    def parse(input) do
        input
        |> String.split("\n")
        |> Map.new(fn line ->
            [left, right] = String.split(line, ": ") |> Enum.map(&String.to_integer/1)
            {left, right}
        end)
    end

    defp will_colide?(time, range) do
        rem(time, (range - 1) * 2) == 0
    end

    def part1(input) do
        input
        |> Enum.filter(fn {depth, range} -> will_colide?(depth, range) end)
        |> Enum.reduce(0, fn {depth, range}, acc -> acc + depth * range end)
    end

    def find_safe(input, delay) do
        if Enum.any?(input, fn {depth, range} -> will_colide?(depth + delay, range) end) do
            find_safe(input, delay + 1)
        else
            delay
        end
    end

    def part2(input) do
        find_safe(input, 0)
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
