cmake_minimum_required(VERSION 3.15)
project(fastbev_deploy VERSION 0.0.1)

# Common setup
include("${CMAKE_CURRENT_SOURCE_DIR}/tools/cmake/common_setup.cmake")

add_executable(fastbev-infer ${sources})
# No stdc++fs: the runner must not use std::filesystem (see src/main.cpp).
target_link_libraries(fastbev-infer ${OpenCV_LIBS} ${BSNN_LIB} ${BSRPC_LIB} pthread dl)
target_link_opencv_sysroot_math(fastbev-infer)
target_link_options(fastbev-infer PRIVATE $<$<CONFIG:Release>:-s>)

install(TARGETS fastbev-infer DESTINATION ${CMAKE_CURRENT_SOURCE_DIR}/prebuild/app)
