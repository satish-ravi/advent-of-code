input = IO.read(:stdio, :eof)

defmodule State do
    defstruct score: 0, depth: 0, garbage: false, skip: false, chars: 0

    def process(_, %{skip: true} = state) do
        %{state | skip: false}
    end

    def process("!", %{garbage: true} = state) do
        %{state | skip: true}
    end

    def process(">", %{garbage: true} = state) do
        %{state | garbage: false}
    end

    def process(_, %{garbage: true} = state) do
        %{state | chars: state.chars + 1}
    end

    def process("<", %{garbage: false} = state) do
        %{state | garbage: true}
    end

    def process("{", state) do
        %{state | depth: state.depth + 1}
    end

    def process("}", state) do
        %{state | depth: state.depth - 1, score: state.score + state.depth}
    end

    def process(",", state) do
        state
    end
end

defmodule Solution do
    def parse(input) do
        input
        |> String.graphemes()
    end

    def run(input) do
        input
        |> Enum.reduce(%State{}, &State.process/2)
    end

    def part1(input) do
        state = run(input)
        state.score
    end

    def part2(input) do
        state = run(input)
        state.chars
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
