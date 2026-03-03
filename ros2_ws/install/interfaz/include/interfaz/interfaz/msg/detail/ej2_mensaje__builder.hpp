// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from interfaz:msg/Ej2Mensaje.idl
// generated code does not contain a copyright notice

#ifndef INTERFAZ__MSG__DETAIL__EJ2_MENSAJE__BUILDER_HPP_
#define INTERFAZ__MSG__DETAIL__EJ2_MENSAJE__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "interfaz/msg/detail/ej2_mensaje__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace interfaz
{

namespace msg
{

namespace builder
{

class Init_Ej2Mensaje_fecha
{
public:
  explicit Init_Ej2Mensaje_fecha(::interfaz::msg::Ej2Mensaje & msg)
  : msg_(msg)
  {}
  ::interfaz::msg::Ej2Mensaje fecha(::interfaz::msg::Ej2Mensaje::_fecha_type arg)
  {
    msg_.fecha = std::move(arg);
    return std::move(msg_);
  }

private:
  ::interfaz::msg::Ej2Mensaje msg_;
};

class Init_Ej2Mensaje_posicion
{
public:
  explicit Init_Ej2Mensaje_posicion(::interfaz::msg::Ej2Mensaje & msg)
  : msg_(msg)
  {}
  Init_Ej2Mensaje_fecha posicion(::interfaz::msg::Ej2Mensaje::_posicion_type arg)
  {
    msg_.posicion = std::move(arg);
    return Init_Ej2Mensaje_fecha(msg_);
  }

private:
  ::interfaz::msg::Ej2Mensaje msg_;
};

class Init_Ej2Mensaje_numero
{
public:
  Init_Ej2Mensaje_numero()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_Ej2Mensaje_posicion numero(::interfaz::msg::Ej2Mensaje::_numero_type arg)
  {
    msg_.numero = std::move(arg);
    return Init_Ej2Mensaje_posicion(msg_);
  }

private:
  ::interfaz::msg::Ej2Mensaje msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::interfaz::msg::Ej2Mensaje>()
{
  return interfaz::msg::builder::Init_Ej2Mensaje_numero();
}

}  // namespace interfaz

#endif  // INTERFAZ__MSG__DETAIL__EJ2_MENSAJE__BUILDER_HPP_
