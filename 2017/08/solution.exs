input = IO.read(:stdio, :eof)

defmodule Instruction do
    defstruct register: "", value: 0, cond_register: "", operator: "", cond_value: ""

    def apply(">", a, b), do: a > b
    def apply("<", a, b), do: a < b
    def apply(">=", a, b), do: a >= b
    def apply("<=", a, b), do: a <= b
    def apply("==", a, b), do: a == b
    def apply("!=", a, b), do: a != b
end

defmodule Solution do
    def parse(input) do
        input
        |> String.split("\n", trim: true)
        |> Enum.map(fn raw ->
            [register, op, value, _, cond_register, cond_op, cond_value] = String.split(raw, " ")
            %Instruction{
                register: register,
                value: if(op == "inc", do: String.to_integer(value), else: -String.to_integer(value)),
                cond_register: cond_register,
                operator: cond_op,
                cond_value: String.to_integer(cond_value)
            }
        end)
    end

    def part1(instructions) do
        registers =
            Enum.reduce(instructions, %{}, fn instruction, registers ->
                if Instruction.apply(
                    instruction.operator,
                    Map.get(registers, instruction.cond_register, 0),
                    instruction.cond_value
                ) do
                    Map.put(
                        registers,
                        instruction.register,
                        Map.get(registers, instruction.register, 0) + instruction.value
                    )
                else
                    registers
                end
            end)

        Map.values(registers) |> Enum.max()
    end

    def part2(instructions) do
        {_, any_max} =
            Enum.reduce(instructions, {%{}, 0}, fn instruction, {registers, any_max} ->
                if Instruction.apply(
                    instruction.operator,
                    Map.get(registers, instruction.cond_register, 0),
                    instruction.cond_value
                ) do
                    new_value = Map.get(registers, instruction.register, 0) + instruction.value
                    registers = Map.put(
                        registers,
                        instruction.register,
                        new_value
                    )
                    {registers, max(any_max, new_value)}
                else
                    {registers, any_max}
                end
            end)
        any_max
    end
end

parsed = Solution.parse(input)
IO.puts("Part 1: #{Solution.part1(parsed)}")
IO.puts("Part 2: #{Solution.part2(parsed)}")
