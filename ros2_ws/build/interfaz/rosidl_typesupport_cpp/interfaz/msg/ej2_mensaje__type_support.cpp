// generated from rosidl_typesupport_cpp/resource/idl__type_support.cpp.em
// with input from interfaz:msg/Ej2Mensaje.idl
// generated code does not contain a copyright notice

#include "cstddef"
#include "rosidl_runtime_c/message_type_support_struct.h"
#include "interfaz/msg/detail/ej2_mensaje__struct.hpp"
#include "rosidl_typesupport_cpp/identifier.hpp"
#include "rosidl_typesupport_cpp/message_type_support.hpp"
#include "rosidl_typesupport_c/type_support_map.h"
#include "rosidl_typesupport_cpp/message_type_support_dispatch.hpp"
#include "rosidl_typesupport_cpp/visibility_control.h"
#include "rosidl_typesupport_interface/macros.h"

namespace interfaz
{

namespace msg
{

namespace rosidl_typesupport_cpp
{

typedef struct _Ej2Mensaje_type_support_ids_t
{
  const char * typesupport_identifier[2];
} _Ej2Mensaje_type_support_ids_t;

static const _Ej2Mensaje_type_support_ids_t _Ej2Mensaje_message_typesupport_ids = {
  {
    "rosidl_typesupport_fastrtps_cpp",  // ::rosidl_typesupport_fastrtps_cpp::typesupport_identifier,
    "rosidl_typesupport_introspection_cpp",  // ::rosidl_typesupport_introspection_cpp::typesupport_identifier,
  }
};

typedef struct _Ej2Mensaje_type_support_symbol_names_t
{
  const char * symbol_name[2];
} _Ej2Mensaje_type_support_symbol_names_t;

#define STRINGIFY_(s) #s
#define STRINGIFY(s) STRINGIFY_(s)

static const _Ej2Mensaje_type_support_symbol_names_t _Ej2Mensaje_message_typesupport_symbol_names = {
  {
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_cpp, interfaz, msg, Ej2Mensaje)),
    STRINGIFY(ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_cpp, interfaz, msg, Ej2Mensaje)),
  }
};

typedef struct _Ej2Mensaje_type_support_data_t
{
  void * data[2];
} _Ej2Mensaje_type_support_data_t;

static _Ej2Mensaje_type_support_data_t _Ej2Mensaje_message_typesupport_data = {
  {
    0,  // will store the shared library later
    0,  // will store the shared library later
  }
};

static const type_support_map_t _Ej2Mensaje_message_typesupport_map = {
  2,
  "interfaz",
  &_Ej2Mensaje_message_typesupport_ids.typesupport_identifier[0],
  &_Ej2Mensaje_message_typesupport_symbol_names.symbol_name[0],
  &_Ej2Mensaje_message_typesupport_data.data[0],
};

static const rosidl_message_type_support_t Ej2Mensaje_message_type_support_handle = {
  ::rosidl_typesupport_cpp::typesupport_identifier,
  reinterpret_cast<const type_support_map_t *>(&_Ej2Mensaje_message_typesupport_map),
  ::rosidl_typesupport_cpp::get_message_typesupport_handle_function,
};

}  // namespace rosidl_typesupport_cpp

}  // namespace msg

}  // namespace interfaz

namespace rosidl_typesupport_cpp
{

template<>
ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
get_message_type_support_handle<interfaz::msg::Ej2Mensaje>()
{
  return &::interfaz::msg::rosidl_typesupport_cpp::Ej2Mensaje_message_type_support_handle;
}

#ifdef __cplusplus
extern "C"
{
#endif

ROSIDL_TYPESUPPORT_CPP_PUBLIC
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_cpp, interfaz, msg, Ej2Mensaje)() {
  return get_message_type_support_handle<interfaz::msg::Ej2Mensaje>();
}

#ifdef __cplusplus
}
#endif
}  // namespace rosidl_typesupport_cpp
