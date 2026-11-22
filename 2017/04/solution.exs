input = IO.read(:stdio, :eof)

defmodule Solution do
    def parse(input) do
        input
        |> String.split("\n", trim: true)
        |> Enum.map(&String.split/1)
    end

    def sorted_word(word) do
      word |> String.graphemes() |> Enum.sort() |> Enum.join()
    end

    def unique?(words) do
      length(words) == words |> MapSet.new() |> MapSet.size()
    end

    def part1(passphrases) do
        Enum.count(passphrases, &unique?/1)
    end

    def part2(passphrases) do
        Enum.count(passphrases, fn words -> words |> Enum.map(&sorted_word/1) |> unique?() end)
    end
end

passphrases = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(passphrases)}")
IO.puts("Part 2: #{Solution.part2(passphrases)}")
